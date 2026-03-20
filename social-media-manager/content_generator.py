#!/usr/bin/env python3
"""
Content Generator - Generate platform-optimized social media content
"""

import os
import json
from datetime import datetime, time
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class ContentGenerator:
    def __init__(self, api_key=None):
        self.client = OpenAI(api_key=api_key or os.getenv('OPENAI_API_KEY'))
        
        # Platform-specific configurations
        self.platform_configs = {
            'instagram': {
                'char_limit': 2200,
                'hashtag_limit': 30,
                'optimal_times': ['6:00', '12:00', '19:00'],
                'content_style': 'visual-first, engaging, story-driven'
            },
            'twitter': {
                'char_limit': 280,
                'hashtag_limit': 3,
                'optimal_times': ['9:00', '12:00', '15:00'],
                'content_style': 'concise, witty, conversation-starting'
            },
            'linkedin': {
                'char_limit': 3000,
                'hashtag_limit': 5,
                'optimal_times': ['8:00', '12:00', '17:00'],
                'content_style': 'professional, insightful, value-driven'
            },
            'tiktok': {
                'char_limit': 150,
                'hashtag_limit': 5,
                'optimal_times': ['6:00', '10:00', '19:00'],
                'content_style': 'trendy, entertaining, hook-focused'
            }
        }

    def generate_content(self, topic, platform, content_type, variations=3):
        """Generate platform-optimized content with multiple variations"""
        
        if platform not in self.platform_configs:
            raise ValueError(f"Unsupported platform: {platform}")
        
        config = self.platform_configs[platform]
        
        # Build the prompt
        prompt = self._build_content_prompt(topic, platform, content_type, config)
        
        results = []
        
        for i in range(variations):
            try:
                response = self.client.chat.completions.create(
                    model="gpt-4",
                    messages=[
                        {"role": "system", "content": "You are an expert social media content creator specializing in platform-specific optimization."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7 + (i * 0.1)  # Increase variation
                )
                
                content = response.choices[0].message.content
                parsed_result = self._parse_content_response(content, platform, config)
                parsed_result['variation'] = i + 1
                results.append(parsed_result)
                
            except Exception as e:
                print(f"Error generating variation {i+1}: {e}")
                continue
        
        return {
            'topic': topic,
            'platform': platform,
            'content_type': content_type,
            'generated_at': datetime.now().isoformat(),
            'variations': results
        }

    def _build_content_prompt(self, topic, platform, content_type, config):
        """Build the content generation prompt"""
        
        return f"""Create a {content_type} for {platform} about: {topic}

Platform Guidelines:
- Character limit: {config['char_limit']}
- Style: {config['content_style']}
- Hashtag limit: {config['hashtag_limit']}

Requirements:
1. Write engaging {content_type} content that fits the platform style
2. Include relevant hashtags (max {config['hashtag_limit']})
3. Add engagement hooks or call-to-action
4. Suggest best posting time from these options: {', '.join(config['optimal_times'])}

Format your response as:
CONTENT:
[Your main content here]

HASHTAGS:
[List hashtags separated by spaces]

HOOK:
[Engagement hook or CTA]

BEST_TIME:
[Suggested posting time]

ENGAGEMENT_TIPS:
[Brief tips for maximizing engagement]"""

    def _parse_content_response(self, response, platform, config):
        """Parse the AI response into structured data"""
        
        sections = {
            'content': '',
            'hashtags': [],
            'hook': '',
            'best_time': '',
            'engagement_tips': ''
        }
        
        current_section = None
        
        for line in response.split('\n'):
            line = line.strip()
            
            if line.startswith('CONTENT:'):
                current_section = 'content'
                continue
            elif line.startswith('HASHTAGS:'):
                current_section = 'hashtags'
                continue
            elif line.startswith('HOOK:'):
                current_section = 'hook'
                continue
            elif line.startswith('BEST_TIME:'):
                current_section = 'best_time'
                continue
            elif line.startswith('ENGAGEMENT_TIPS:'):
                current_section = 'engagement_tips'
                continue
            
            if current_section and line:
                if current_section == 'hashtags':
                    # Parse hashtags
                    hashtags = [tag.strip() for tag in line.split() if tag.strip().startswith('#')]
                    sections['hashtags'].extend(hashtags)
                elif current_section == 'content':
                    sections['content'] += line + '\n'
                else:
                    sections[current_section] += line + ' '
        
        # Clean up
        sections['content'] = sections['content'].strip()
        sections['hook'] = sections['hook'].strip()
        sections['best_time'] = sections['best_time'].strip()
        sections['engagement_tips'] = sections['engagement_tips'].strip()
        
        # Ensure hashtag limits
        sections['hashtags'] = sections['hashtags'][:config['hashtag_limit']]
        
        return sections

    def generate_hashtag_research(self, topic, platform):
        """Generate categorized hashtags for a topic"""
        
        config = self.platform_configs[platform]
        
        prompt = f"""Research and categorize hashtags for "{topic}" on {platform}.

Create hashtags in these categories:
1. High-volume (popular, competitive)
2. Medium-volume (moderate reach)
3. Niche (specific, targeted)
4. Branded (unique, memorable)

Platform limit: {config['hashtag_limit']} hashtags total

Format as:
HIGH_VOLUME: #tag1 #tag2
MEDIUM_VOLUME: #tag1 #tag2  
NICHE: #tag1 #tag2
BRANDED: #tag1 #tag2

Ensure all hashtags are relevant and follow {platform} best practices."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a social media hashtag research expert."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5
            )
            
            return self._parse_hashtag_response(response.choices[0].message.content)
            
        except Exception as e:
            print(f"Error generating hashtags: {e}")
            return None

    def _parse_hashtag_response(self, response):
        """Parse hashtag research response"""
        
        categories = {
            'high_volume': [],
            'medium_volume': [],
            'niche': [],
            'branded': []
        }
        
        for line in response.split('\n'):
            line = line.strip()
            
            if line.startswith('HIGH_VOLUME:'):
                tags = [tag.strip() for tag in line.replace('HIGH_VOLUME:', '').split() if tag.strip().startswith('#')]
                categories['high_volume'] = tags
            elif line.startswith('MEDIUM_VOLUME:'):
                tags = [tag.strip() for tag in line.replace('MEDIUM_VOLUME:', '').split() if tag.strip().startswith('#')]
                categories['medium_volume'] = tags
            elif line.startswith('NICHE:'):
                tags = [tag.strip() for tag in line.replace('NICHE:', '').split() if tag.strip().startswith('#')]
                categories['niche'] = tags
            elif line.startswith('BRANDED:'):
                tags = [tag.strip() for tag in line.replace('BRANDED:', '').split() if tag.strip().startswith('#')]
                categories['branded'] = tags
        
        return categories

def main():
    """CLI for content generator"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Generate social media content')
    parser.add_argument('topic', help='Content topic')
    parser.add_argument('platform', choices=['instagram', 'twitter', 'linkedin', 'tiktok'], help='Social platform')
    parser.add_argument('content_type', choices=['post', 'caption', 'thread', 'story'], help='Content type')
    parser.add_argument('--variations', type=int, default=3, help='Number of variations to generate')
    parser.add_argument('--output', help='Output file path')
    
    args = parser.parse_args()
    
    generator = ContentGenerator()
    result = generator.generate_content(args.topic, args.platform, args.content_type, args.variations)
    
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"Content saved to {args.output}")
    else:
        print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()