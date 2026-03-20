#!/usr/bin/env python3
"""
Hashtag Researcher - Research and categorize hashtags for social media optimization
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class HashtagResearcher:
    def __init__(self, api_key=None):
        self.client = OpenAI(api_key=api_key or os.getenv('OPENAI_API_KEY'))
        
        # Platform-specific hashtag guidelines
        self.platform_guidelines = {
            'instagram': {
                'optimal_count': 25,
                'max_count': 30,
                'character_limit': 100,
                'style': 'Mix of popular and niche, community-focused',
                'categories': ['high_volume', 'medium_volume', 'niche', 'branded', 'community']
            },
            'twitter': {
                'optimal_count': 2,
                'max_count': 3,
                'character_limit': 25,
                'style': 'Trending topics, concise, conversation starters',
                'categories': ['trending', 'niche', 'branded']
            },
            'linkedin': {
                'optimal_count': 3,
                'max_count': 5,
                'character_limit': 50,
                'style': 'Professional, industry-specific, thought leadership',
                'categories': ['industry', 'professional', 'niche', 'branded']
            },
            'tiktok': {
                'optimal_count': 4,
                'max_count': 5,
                'character_limit': 30,
                'style': 'Trending, viral, challenge-based, entertainment',
                'categories': ['trending', 'viral', 'challenge', 'niche', 'branded']
            }
        }

    def research_hashtags(self, niche, topic=None, platform='instagram', additional_context=None):
        """Research hashtags for a specific niche and topic"""
        
        if platform not in self.platform_guidelines:
            raise ValueError(f"Unsupported platform: {platform}")
        
        guidelines = self.platform_guidelines[platform]
        
        # Generate hashtag research
        hashtag_data = self._generate_hashtag_categories(niche, topic, platform, guidelines, additional_context)
        
        # Optimize hashtag mix
        optimized_sets = self._create_optimized_sets(hashtag_data, guidelines)
        
        return {
            'niche': niche,
            'topic': topic,
            'platform': platform,
            'hashtag_categories': hashtag_data,
            'optimized_sets': optimized_sets,
            'guidelines': guidelines,
            'researched_at': __import__('datetime').datetime.now().isoformat()
        }

    def _generate_hashtag_categories(self, niche, topic, platform, guidelines, additional_context):
        """Generate categorized hashtags using AI"""
        
        topic_context = f" about {topic}" if topic else ""
        context_info = f"\nAdditional Context: {additional_context}" if additional_context else ""
        
        prompt = f"""Research hashtags for {niche} content{topic_context} on {platform}.

Platform Guidelines:
- Optimal count: {guidelines['optimal_count']} hashtags
- Max count: {guidelines['max_count']} hashtags
- Style: {guidelines['style']}
- Categories needed: {', '.join(guidelines['categories'])}
{context_info}

Generate hashtags in these categories:

1. HIGH_VOLUME: Popular hashtags (100K+ posts) - broad reach but high competition
2. MEDIUM_VOLUME: Moderate hashtags (10K-100K posts) - good reach with moderate competition
3. NICHE: Specific hashtags (1K-10K posts) - targeted audience, lower competition
4. BRANDED: Unique hashtags for branding - memorable, brandable terms
5. COMMUNITY: Community/engagement hashtags (if applicable)

Requirements:
- All hashtags must be relevant to {niche}
- Include mix of evergreen and trending hashtags
- Consider {platform}-specific user behavior
- Provide 5-10 hashtags per category
- Format: #hashtag (no spaces, proper capitalization)

Format your response as:
HIGH_VOLUME:
#hashtag1 #hashtag2 #hashtag3...

MEDIUM_VOLUME:
#hashtag1 #hashtag2 #hashtag3...

NICHE:
#hashtag1 #hashtag2 #hashtag3...

BRANDED:
#hashtag1 #hashtag2 #hashtag3...

COMMUNITY:
#hashtag1 #hashtag2 #hashtag3..."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": f"You are a {platform} hashtag research expert with deep knowledge of social media trends and algorithms."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.6
            )
            
            return self._parse_hashtag_categories(response.choices[0].message.content, guidelines)
            
        except Exception as e:
            print(f"Error researching hashtags: {e}")
            return self._create_fallback_hashtags(niche, topic)

    def _parse_hashtag_categories(self, response, guidelines):
        """Parse AI response into categorized hashtags"""
        
        categories = {category: [] for category in guidelines['categories']}
        current_category = None
        
        for line in response.split('\n'):
            line = line.strip()
            
            # Check for category headers
            if line.startswith('HIGH_VOLUME:'):
                current_category = 'high_volume'
                continue
            elif line.startswith('MEDIUM_VOLUME:'):
                current_category = 'medium_volume'
                continue
            elif line.startswith('NICHE:'):
                current_category = 'niche'
                continue
            elif line.startswith('BRANDED:'):
                current_category = 'branded'
                continue
            elif line.startswith('COMMUNITY:'):
                current_category = 'community'
                continue
            elif line.startswith('TRENDING:'):
                current_category = 'trending'
                continue
            elif line.startswith('INDUSTRY:'):
                current_category = 'industry'
                continue
            elif line.startswith('PROFESSIONAL:'):
                current_category = 'professional'
                continue
            elif line.startswith('VIRAL:'):
                current_category = 'viral'
                continue
            elif line.startswith('CHALLENGE:'):
                current_category = 'challenge'
                continue
            
            # Extract hashtags from the line
            if current_category and line:
                hashtags = [tag.strip() for tag in line.split() if tag.strip().startswith('#')]
                if current_category in categories:
                    categories[current_category].extend(hashtags)
        
        # Clean and validate hashtags
        for category, hashtags in categories.items():
            categories[category] = self._clean_hashtags(hashtags)
        
        return categories

    def _clean_hashtags(self, hashtags):
        """Clean and validate hashtags"""
        
        cleaned = []
        for hashtag in hashtags:
            # Remove any non-hashtag characters and clean up
            cleaned_tag = hashtag.strip()
            if cleaned_tag.startswith('#') and len(cleaned_tag) > 1:
                # Remove special characters except letters, numbers, and underscores
                tag_content = ''.join(c for c in cleaned_tag[1:] if c.isalnum() or c == '_')
                if tag_content:
                    cleaned.append(f"#{tag_content}")
        
        # Remove duplicates while preserving order
        seen = set()
        unique_cleaned = []
        for tag in cleaned:
            if tag.lower() not in seen:
                seen.add(tag.lower())
                unique_cleaned.append(tag)
        
        return unique_cleaned

    def _create_optimized_sets(self, hashtag_data, guidelines):
        """Create optimized hashtag sets for different use cases"""
        
        optimal_count = guidelines['optimal_count']
        sets = {}
        
        # High Reach Set (focus on popular hashtags)
        high_reach = []
        high_reach.extend(hashtag_data.get('high_volume', [])[:max(1, optimal_count//2)])
        high_reach.extend(hashtag_data.get('medium_volume', [])[:max(1, optimal_count//3)])
        high_reach.extend(hashtag_data.get('niche', [])[:max(1, optimal_count//6)])
        sets['high_reach'] = high_reach[:optimal_count]
        
        # Targeted Set (focus on niche hashtags)
        targeted = []
        targeted.extend(hashtag_data.get('niche', [])[:max(1, optimal_count//2)])
        targeted.extend(hashtag_data.get('medium_volume', [])[:max(1, optimal_count//3)])
        targeted.extend(hashtag_data.get('high_volume', [])[:max(1, optimal_count//6)])
        sets['targeted'] = targeted[:optimal_count]
        
        # Balanced Set (mix of all categories)
        balanced = []
        categories = list(hashtag_data.keys())
        per_category = max(1, optimal_count // len(categories))
        
        for category, hashtags in hashtag_data.items():
            balanced.extend(hashtags[:per_category])
        
        sets['balanced'] = balanced[:optimal_count]
        
        # Branded Set (focus on branding and community)
        branded = []
        branded.extend(hashtag_data.get('branded', []))
        branded.extend(hashtag_data.get('community', []))
        branded.extend(hashtag_data.get('niche', []))
        sets['branded'] = branded[:optimal_count]
        
        return sets

    def _create_fallback_hashtags(self, niche, topic):
        """Create basic hashtags as fallback"""
        
        fallback = {
            'high_volume': [f"#{niche.lower().replace(' ', '')}"],
            'medium_volume': [],
            'niche': [],
            'branded': []
        }
        
        if topic:
            fallback['niche'].append(f"#{topic.lower().replace(' ', '')}")
        
        return fallback

    def analyze_hashtag_performance(self, hashtags, platform):
        """Analyze estimated performance of hashtag sets"""
        
        analysis = {
            'total_hashtags': len(hashtags),
            'estimated_reach': self._estimate_reach(hashtags),
            'competition_level': self._analyze_competition(hashtags),
            'relevance_score': self._calculate_relevance(hashtags),
            'platform_optimization': self._check_platform_optimization(hashtags, platform)
        }
        
        return analysis

    def _estimate_reach(self, hashtags):
        """Estimate potential reach based on hashtag characteristics"""
        
        reach_indicators = {
            'high': ['trending', 'viral', 'popular', 'love', 'life', 'happy'],
            'medium': ['tips', 'tutorial', 'guide', 'how', 'best'],
            'low': ['niche', 'specific', 'custom']
        }
        
        reach_score = 0
        for hashtag in hashtags:
            hashtag_lower = hashtag.lower()
            if any(indicator in hashtag_lower for indicator in reach_indicators['high']):
                reach_score += 3
            elif any(indicator in hashtag_lower for indicator in reach_indicators['medium']):
                reach_score += 2
            else:
                reach_score += 1
        
        return min(100, (reach_score / len(hashtags)) * 25) if hashtags else 0

    def _analyze_competition(self, hashtags):
        """Analyze competition level of hashtags"""
        
        # Simplified competition analysis based on hashtag characteristics
        high_competition_indicators = ['love', 'life', 'happy', 'follow', 'like']
        
        competition_score = 0
        for hashtag in hashtags:
            hashtag_lower = hashtag.lower()
            if any(indicator in hashtag_lower for indicator in high_competition_indicators):
                competition_score += 3
            elif len(hashtag) < 10:  # Short hashtags tend to be more competitive
                competition_score += 2
            else:
                competition_score += 1
        
        avg_competition = competition_score / len(hashtags) if hashtags else 0
        
        if avg_competition >= 2.5:
            return 'high'
        elif avg_competition >= 1.5:
            return 'medium'
        else:
            return 'low'

    def _calculate_relevance(self, hashtags):
        """Calculate relevance score for hashtags"""
        
        # Basic relevance calculation (in real implementation, this would be more sophisticated)
        if not hashtags:
            return 0
        
        # For now, assume all hashtags are relevant since they're AI-generated
        # In a real implementation, you'd check against content and niche keywords
        return 85  # High relevance score

    def _check_platform_optimization(self, hashtags, platform):
        """Check if hashtags are optimized for the platform"""
        
        guidelines = self.platform_guidelines[platform]
        
        optimization = {
            'count_optimal': len(hashtags) <= guidelines['optimal_count'],
            'within_limits': len(hashtags) <= guidelines['max_count'],
            'length_appropriate': all(len(tag) <= guidelines['character_limit'] for tag in hashtags)
        }
        
        optimization['score'] = sum(optimization.values()) / len(optimization) * 100
        
        return optimization

    def generate_hashtag_calendar(self, niche, platforms, days=7):
        """Generate hashtag suggestions for multiple days and platforms"""
        
        calendar = {}
        
        for day in range(days):
            day_key = f"day_{day + 1}"
            calendar[day_key] = {}
            
            for platform in platforms:
                # Generate topic variation for each day
                topics = [
                    "tips and tutorials",
                    "behind the scenes",
                    "motivational content",
                    "educational content",
                    "community engagement",
                    "product showcase",
                    "industry insights"
                ]
                
                topic = topics[day % len(topics)]
                research_result = self.research_hashtags(niche, topic, platform)
                
                calendar[day_key][platform] = {
                    'topic_focus': topic,
                    'recommended_set': research_result['optimized_sets']['balanced'],
                    'alternative_sets': {
                        'high_reach': research_result['optimized_sets']['high_reach'],
                        'targeted': research_result['optimized_sets']['targeted']
                    }
                }
        
        return calendar

def main():
    """CLI for hashtag researcher"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Research social media hashtags')
    parser.add_argument('niche', help='Business niche or industry')
    parser.add_argument('--topic', help='Specific topic (optional)')
    parser.add_argument('--platform', choices=['instagram', 'twitter', 'linkedin', 'tiktok'], 
                       default='instagram', help='Social media platform')
    parser.add_argument('--context', help='Additional context for hashtag research')
    parser.add_argument('--calendar', action='store_true', help='Generate hashtag calendar')
    parser.add_argument('--days', type=int, default=7, help='Days for calendar (with --calendar)')
    parser.add_argument('--platforms', nargs='+', help='Multiple platforms for calendar')
    parser.add_argument('--output', help='Output file path')
    
    args = parser.parse_args()
    
    researcher = HashtagResearcher()
    
    if args.calendar:
        platforms = args.platforms or [args.platform]
        result = researcher.generate_hashtag_calendar(args.niche, platforms, args.days)
    else:
        result = researcher.research_hashtags(args.niche, args.topic, args.platform, args.context)
    
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"Hashtag research saved to {args.output}")
    else:
        print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()