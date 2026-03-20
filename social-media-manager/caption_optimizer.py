#!/usr/bin/env python3
"""
Caption Optimizer - Optimize social media captions for maximum engagement
"""

import os
import json
import re
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class CaptionOptimizer:
    def __init__(self, api_key=None):
        self.client = OpenAI(api_key=api_key or os.getenv('OPENAI_API_KEY'))
        
        # Platform-specific configurations
        self.platform_configs = {
            'instagram': {
                'char_limit': 2200,
                'hashtag_limit': 30,
                'style': 'Visual storytelling with emojis, authentic tone',
                'engagement_factors': ['storytelling', 'emojis', 'questions', 'user_tags']
            },
            'twitter': {
                'char_limit': 280,
                'hashtag_limit': 3,
                'style': 'Concise, witty, conversational',
                'engagement_factors': ['trending_topics', 'questions', 'threads', 'retweet_hooks']
            },
            'linkedin': {
                'char_limit': 3000,
                'hashtag_limit': 5,
                'style': 'Professional, thought-provoking, industry insights',
                'engagement_factors': ['industry_insights', 'professional_stories', 'data_points', 'career_tips']
            },
            'tiktok': {
                'char_limit': 150,
                'hashtag_limit': 5,
                'style': 'Trendy, entertaining, hook-focused',
                'engagement_factors': ['trending_sounds', 'challenges', 'quick_hooks', 'entertainment']
            }
        }

    def optimize_caption(self, draft_caption, platform, target_audience=None, brand_voice=None):
        """Optimize a draft caption for maximum engagement"""
        
        if platform not in self.platform_configs:
            raise ValueError(f"Unsupported platform: {platform}")
        
        config = self.platform_configs[platform]
        
        # Analyze the original caption
        analysis = self._analyze_caption(draft_caption, platform)
        
        # Generate optimized version
        optimized = self._generate_optimized_caption(
            draft_caption, platform, config, target_audience, brand_voice
        )
        
        # Generate hashtags
        hashtags = self._generate_hashtags(draft_caption, platform, config)
        
        # Calculate engagement score
        engagement_score = self._calculate_engagement_score(optimized, platform, config)
        
        return {
            'original_caption': draft_caption,
            'optimized_caption': optimized['content'],
            'hashtags': hashtags,
            'platform': platform,
            'character_count': len(optimized['content']),
            'engagement_score': engagement_score,
            'optimization_notes': optimized['notes'],
            'emoji_suggestions': optimized['emojis'],
            'analysis': analysis,
            'optimized_at': __import__('datetime').datetime.now().isoformat()
        }

    def _analyze_caption(self, caption, platform):
        """Analyze the original caption for strengths and weaknesses"""
        
        config = self.platform_configs[platform]
        
        analysis = {
            'length': len(caption),
            'length_status': 'optimal' if len(caption) <= config['char_limit'] else 'too_long',
            'has_hook': bool(re.search(r'^.{1,50}[!?]', caption)),
            'has_call_to_action': bool(re.search(r'\b(comment|share|like|follow|tag|try|visit|check|click)\b', caption, re.IGNORECASE)),
            'emoji_count': len(re.findall(r'[^\w\s,]', caption)),
            'hashtag_count': len(re.findall(r'#\w+', caption)),
            'question_count': caption.count('?'),
            'engagement_elements': []
        }
        
        # Check for platform-specific engagement elements
        engagement_factors = config['engagement_factors']
        
        if 'questions' in engagement_factors and analysis['question_count'] > 0:
            analysis['engagement_elements'].append('questions')
        
        if 'emojis' in engagement_factors and analysis['emoji_count'] > 0:
            analysis['engagement_elements'].append('emojis')
        
        if 'user_tags' in engagement_factors and '@' in caption:
            analysis['engagement_elements'].append('user_tags')
        
        return analysis

    def _generate_optimized_caption(self, draft_caption, platform, config, target_audience, brand_voice):
        """Generate optimized caption using AI"""
        
        prompt = f"""Optimize this {platform} caption for maximum engagement:

Original Caption: "{draft_caption}"

Platform Guidelines:
- Character limit: {config['char_limit']}
- Style: {config['style']}
- Key engagement factors: {', '.join(config['engagement_factors'])}

Additional Context:
- Target Audience: {target_audience or 'General audience'}
- Brand Voice: {brand_voice or 'Authentic and engaging'}

Optimization Requirements:
1. Improve the hook/opening line to grab attention
2. Enhance readability and flow
3. Add appropriate emojis where they enhance meaning
4. Include a clear call-to-action
5. Optimize for {platform} algorithm and user behavior
6. Stay within character limit
7. Maintain the original message intent

Format your response as:
OPTIMIZED_CAPTION:
[Your optimized caption here]

EMOJIS_USED:
[List specific emojis and where to place them]

OPTIMIZATION_NOTES:
[Explain key changes made and why]

ENGAGEMENT_HOOKS:
[Specific elements added to boost engagement]"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": f"You are an expert {platform} content optimizer specializing in viral content and engagement psychology."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            
            return self._parse_optimization_response(response.choices[0].message.content)
            
        except Exception as e:
            print(f"Error optimizing caption: {e}")
            return {
                'content': draft_caption,
                'emojis': [],
                'notes': f"Optimization failed: {e}",
                'hooks': []
            }

    def _parse_optimization_response(self, response):
        """Parse the AI optimization response"""
        
        result = {
            'content': '',
            'emojis': [],
            'notes': '',
            'hooks': []
        }
        
        current_section = None
        
        for line in response.split('\n'):
            line = line.strip()
            
            if line.startswith('OPTIMIZED_CAPTION:'):
                current_section = 'content'
                continue
            elif line.startswith('EMOJIS_USED:'):
                current_section = 'emojis'
                continue
            elif line.startswith('OPTIMIZATION_NOTES:'):
                current_section = 'notes'
                continue
            elif line.startswith('ENGAGEMENT_HOOKS:'):
                current_section = 'hooks'
                continue
            
            if current_section and line:
                if current_section == 'content':
                    result['content'] += line + '\n'
                elif current_section == 'emojis':
                    result['emojis'].append(line)
                elif current_section == 'notes':
                    result['notes'] += line + ' '
                elif current_section == 'hooks':
                    result['hooks'].append(line)
        
        # Clean up
        result['content'] = result['content'].strip()
        result['notes'] = result['notes'].strip()
        
        return result

    def _generate_hashtags(self, caption, platform, config):
        """Generate optimized hashtags for the caption"""
        
        prompt = f"""Generate optimized hashtags for this {platform} content:

Caption: "{caption}"

Requirements:
- Maximum {config['hashtag_limit']} hashtags
- Mix of popular and niche hashtags
- Relevant to the content and platform
- Follow {platform} hashtag best practices

Create a strategic mix:
- 30% high-volume hashtags (broad reach)
- 40% medium-volume hashtags (targeted reach)
- 30% niche hashtags (specific audience)

Return only the hashtags, separated by spaces, starting with #"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": f"You are a {platform} hashtag research specialist."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5
            )
            
            hashtag_text = response.choices[0].message.content.strip()
            hashtags = [tag.strip() for tag in hashtag_text.split() if tag.startswith('#')]
            
            return hashtags[:config['hashtag_limit']]
            
        except Exception as e:
            print(f"Error generating hashtags: {e}")
            return []

    def _calculate_engagement_score(self, optimized_content, platform, config):
        """Calculate estimated engagement score (0-100)"""
        
        content = optimized_content['content']
        score = 0
        max_score = 100
        
        # Length score (20 points)
        length_ratio = len(content) / config['char_limit']
        if 0.3 <= length_ratio <= 0.8:  # Sweet spot
            score += 20
        elif 0.1 <= length_ratio <= 0.9:
            score += 15
        else:
            score += 5
        
        # Hook score (25 points)
        if content and (content[0].isupper() or content.startswith(('🔥', '💡', '🚨', '📝'))):
            score += 15
        if re.search(r'^.{1,50}[!?]', content):
            score += 10
        
        # Call-to-action score (20 points)
        cta_patterns = [
            r'\b(comment|share|like|follow|tag|try|visit|check|click)\b',
            r'\b(what do you think|tell me|let me know)\b',
            r'[?]{1,2}$'
        ]
        cta_count = sum(1 for pattern in cta_patterns if re.search(pattern, content, re.IGNORECASE))
        score += min(20, cta_count * 10)
        
        # Platform-specific factors (20 points)
        platform_score = 0
        
        if platform == 'instagram':
            emoji_count = len(re.findall(r'[^\w\s,.]', content))
            platform_score += min(10, emoji_count * 2)
            if 'story' in content.lower() or 'behind' in content.lower():
                platform_score += 10
        
        elif platform == 'twitter':
            if len(content) <= 200:  # Conciseness bonus
                platform_score += 10
            if re.search(r'#\w+', content):
                platform_score += 10
        
        elif platform == 'linkedin':
            if any(word in content.lower() for word in ['insights', 'experience', 'learn', 'professional']):
                platform_score += 15
            if re.search(r'\d+%|\$\d+|years?', content):  # Data points
                platform_score += 5
        
        elif platform == 'tiktok':
            if any(word in content.lower() for word in ['trending', 'viral', 'pov', 'fyp']):
                platform_score += 15
            if content.count('!') >= 2:
                platform_score += 5
        
        score += min(20, platform_score)
        
        # Engagement elements score (15 points)
        engagement_score = 0
        if '?' in content:
            engagement_score += 5
        if '@' in content:
            engagement_score += 5
        if re.search(r'\b(you|your)\b', content, re.IGNORECASE):
            engagement_score += 5
        
        score += min(15, engagement_score)
        
        return min(max_score, score)

    def batch_optimize(self, captions_data, platform):
        """Optimize multiple captions at once"""
        
        results = []
        
        for i, caption_data in enumerate(captions_data):
            if isinstance(caption_data, str):
                caption = caption_data
                target_audience = None
                brand_voice = None
            else:
                caption = caption_data.get('caption', '')
                target_audience = caption_data.get('target_audience')
                brand_voice = caption_data.get('brand_voice')
            
            try:
                result = self.optimize_caption(caption, platform, target_audience, brand_voice)
                result['batch_index'] = i
                results.append(result)
            except Exception as e:
                results.append({
                    'batch_index': i,
                    'original_caption': caption,
                    'error': str(e)
                })
        
        return results

def main():
    """CLI for caption optimizer"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Optimize social media captions')
    parser.add_argument('caption', help='Caption to optimize (or file path if --file)')
    parser.add_argument('platform', choices=['instagram', 'twitter', 'linkedin', 'tiktok'], help='Social platform')
    parser.add_argument('--target-audience', help='Target audience description')
    parser.add_argument('--brand-voice', help='Brand voice description')
    parser.add_argument('--file', action='store_true', help='Treat caption argument as file path')
    parser.add_argument('--output', help='Output file path')
    
    args = parser.parse_args()
    
    optimizer = CaptionOptimizer()
    
    if args.file:
        with open(args.caption, 'r') as f:
            caption_text = f.read().strip()
    else:
        caption_text = args.caption
    
    result = optimizer.optimize_caption(
        caption_text,
        args.platform,
        args.target_audience,
        args.brand_voice
    )
    
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"Optimization saved to {args.output}")
    else:
        print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()