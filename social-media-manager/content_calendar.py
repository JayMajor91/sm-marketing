#!/usr/bin/env python3
"""
Content Calendar - Generate weekly social media content calendar
"""

import os
import json
from datetime import datetime, timedelta
from openai import OpenAI
from dotenv import load_dotenv
import random

# Load environment variables
load_dotenv()

class ContentCalendar:
    def __init__(self, api_key=None):
        self.client = OpenAI(api_key=api_key or os.getenv('OPENAI_API_KEY'))
        
        # Content mix ratios
        self.content_mix = {
            'educational': 0.40,
            'entertaining': 0.20,
            'promotional': 0.20,
            'engagement': 0.20
        }
        
        # Platform-specific posting times (24-hour format)
        self.optimal_times = {
            'instagram': ['08:00', '12:00', '17:00', '20:00'],
            'twitter': ['09:00', '12:00', '15:00', '18:00'],
            'linkedin': ['08:00', '12:00', '17:00', '19:00'],
            'tiktok': ['06:00', '10:00', '16:00', '20:00']
        }

    def generate_calendar(self, brand_name, niche, target_audience, platforms, posts_per_week=3, start_date=None):
        """Generate a weekly content calendar"""
        
        if start_date is None:
            start_date = datetime.now().date()
        elif isinstance(start_date, str):
            start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
        
        # Calculate content distribution
        total_posts = len(platforms) * posts_per_week
        content_distribution = self._calculate_content_distribution(total_posts)
        
        # Generate content topics and calendar
        topics = self._generate_content_topics(brand_name, niche, target_audience, content_distribution)
        calendar = self._create_weekly_calendar(topics, platforms, posts_per_week, start_date)
        
        return {
            'brand_name': brand_name,
            'niche': niche,
            'target_audience': target_audience,
            'platforms': platforms,
            'posts_per_week': posts_per_week,
            'start_date': start_date.isoformat(),
            'end_date': (start_date + timedelta(days=6)).isoformat(),
            'content_mix': content_distribution,
            'total_posts': len(calendar),
            'calendar': calendar,
            'generated_at': datetime.now().isoformat()
        }

    def _calculate_content_distribution(self, total_posts):
        """Calculate how many posts of each type to create"""
        
        distribution = {}
        for content_type, ratio in self.content_mix.items():
            count = max(1, round(total_posts * ratio))
            distribution[content_type] = count
        
        # Adjust if total doesn't match
        current_total = sum(distribution.values())
        if current_total != total_posts:
            # Adjust the largest category
            largest_category = max(distribution.keys(), key=lambda k: distribution[k])
            distribution[largest_category] += (total_posts - current_total)
        
        return distribution

    def _generate_content_topics(self, brand_name, niche, target_audience, content_distribution):
        """Generate content topics using AI"""
        
        topics = []
        
        for content_type, count in content_distribution.items():
            for i in range(count):
                topic = self._generate_single_topic(brand_name, niche, target_audience, content_type)
                if topic:
                    topics.append({
                        'content_type': content_type,
                        'topic': topic['topic'],
                        'description': topic['description'],
                        'key_points': topic['key_points']
                    })
        
        return topics

    def _generate_single_topic(self, brand_name, niche, target_audience, content_type):
        """Generate a single content topic"""
        
        prompt = f"""Generate a {content_type} social media content idea for:
Brand: {brand_name}
Niche: {niche}
Target Audience: {target_audience}

Content Type Guidelines:
- Educational: Teach something valuable, how-to guides, tips, industry insights
- Entertaining: Humor, behind-the-scenes, stories, trends, challenges
- Promotional: Product features, testimonials, case studies, announcements
- Engagement: Questions, polls, user-generated content, community building

Format your response as:
TOPIC: [Brief topic title]
DESCRIPTION: [2-3 sentence description of the content]
KEY_POINTS: [3-4 bullet points for the content]

Make it specific, actionable, and engaging for the target audience."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a social media content strategist expert at creating engaging content calendars."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8
            )
            
            return self._parse_topic_response(response.choices[0].message.content)
            
        except Exception as e:
            print(f"Error generating topic: {e}")
            return None

    def _parse_topic_response(self, response):
        """Parse AI topic response"""
        
        topic_data = {
            'topic': '',
            'description': '',
            'key_points': []
        }
        
        for line in response.split('\n'):
            line = line.strip()
            
            if line.startswith('TOPIC:'):
                topic_data['topic'] = line.replace('TOPIC:', '').strip()
            elif line.startswith('DESCRIPTION:'):
                topic_data['description'] = line.replace('DESCRIPTION:', '').strip()
            elif line.startswith('KEY_POINTS:'):
                continue
            elif line.startswith('-') or line.startswith('•'):
                topic_data['key_points'].append(line.lstrip('- •').strip())
        
        return topic_data if topic_data['topic'] else None

    def _create_weekly_calendar(self, topics, platforms, posts_per_week, start_date):
        """Create the actual calendar with dates and times"""
        
        calendar = []
        
        # Distribute topics across platforms and days
        platform_schedules = self._distribute_posts_across_week(platforms, posts_per_week)
        
        topic_index = 0
        
        for day_offset in range(7):  # One week
            current_date = start_date + timedelta(days=day_offset)
            
            for platform, daily_posts in platform_schedules.items():
                if day_offset < len(daily_posts) and daily_posts[day_offset] > 0:
                    for post_num in range(daily_posts[day_offset]):
                        if topic_index < len(topics):
                            topic = topics[topic_index]
                            
                            # Generate actual content for this post
                            content = self._generate_post_content(topic, platform)
                            
                            # Select optimal posting time
                            posting_time = random.choice(self.optimal_times[platform])
                            
                            calendar_entry = {
                                'id': f"{current_date.isoformat()}_{platform}_{post_num}",
                                'date': current_date.isoformat(),
                                'time': posting_time,
                                'platform': platform,
                                'content_type': topic['content_type'],
                                'topic': topic['topic'],
                                'description': topic['description'],
                                'content': content['content'],
                                'hashtags': content['hashtags'],
                                'engagement_hook': content['hook']
                            }
                            
                            calendar.append(calendar_entry)
                            topic_index += 1
        
        # Sort calendar by date and time
        calendar.sort(key=lambda x: (x['date'], x['time']))
        
        return calendar

    def _distribute_posts_across_week(self, platforms, posts_per_week):
        """Distribute posts evenly across the week for each platform"""
        
        schedule = {}
        
        for platform in platforms:
            # Create a week schedule (7 days)
            daily_posts = [0] * 7
            
            # Distribute posts across weekdays (Monday-Friday preferred)
            posts_to_distribute = posts_per_week
            
            # First pass: distribute evenly across weekdays
            weekdays = 5
            base_posts_per_day = posts_to_distribute // weekdays
            extra_posts = posts_to_distribute % weekdays
            
            for day in range(weekdays):  # Monday to Friday
                daily_posts[day] = base_posts_per_day
                if day < extra_posts:
                    daily_posts[day] += 1
            
            schedule[platform] = daily_posts
        
        return schedule

    def _generate_post_content(self, topic_data, platform):
        """Generate specific post content for a topic and platform"""
        
        platform_limits = {
            'instagram': 2200,
            'twitter': 280,
            'linkedin': 3000,
            'tiktok': 150
        }
        
        hashtag_limits = {
            'instagram': 30,
            'twitter': 3,
            'linkedin': 5,
            'tiktok': 5
        }
        
        prompt = f"""Create a {platform} post based on this topic:

Topic: {topic_data['topic']}
Content Type: {topic_data['content_type']}
Description: {topic_data['description']}
Key Points: {', '.join(topic_data['key_points'])}

Platform Requirements:
- Character limit: {platform_limits[platform]}
- Platform style: {self._get_platform_style(platform)}
- Hashtag limit: {hashtag_limits[platform]}

Create engaging content that includes:
1. Hook/attention grabber
2. Main content following the topic
3. Call-to-action
4. Relevant hashtags

Format as:
CONTENT:
[Main post content]

HASHTAGS:
[Hashtags separated by spaces]

HOOK:
[Engagement hook or opening line]"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": f"You are an expert {platform} content creator."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            
            return self._parse_content_response(response.choices[0].message.content, hashtag_limits[platform])
            
        except Exception as e:
            print(f"Error generating post content: {e}")
            return {
                'content': f"Content about: {topic_data['topic']}",
                'hashtags': [f"#{topic_data['topic'].lower().replace(' ', '')}"],
                'hook': 'Engaging content coming soon!'
            }

    def _get_platform_style(self, platform):
        """Get platform-specific style guidelines"""
        
        styles = {
            'instagram': 'Visual storytelling, authentic, inspiring, use emojis',
            'twitter': 'Concise, conversational, trending, thought-provoking',
            'linkedin': 'Professional, educational, industry insights, networking',
            'tiktok': 'Fun, trendy, quick hooks, entertainment focused'
        }
        
        return styles.get(platform, 'Engaging and platform-appropriate')

    def _parse_content_response(self, response, hashtag_limit):
        """Parse content generation response"""
        
        content_data = {
            'content': '',
            'hashtags': [],
            'hook': ''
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
            
            if current_section and line:
                if current_section == 'hashtags':
                    hashtags = [tag.strip() for tag in line.split() if tag.strip().startswith('#')]
                    content_data['hashtags'].extend(hashtags)
                elif current_section == 'content':
                    content_data['content'] += line + '\n'
                else:
                    content_data[current_section] += line + ' '
        
        # Clean up and apply limits
        content_data['content'] = content_data['content'].strip()
        content_data['hook'] = content_data['hook'].strip()
        content_data['hashtags'] = content_data['hashtags'][:hashtag_limit]
        
        return content_data

    def export_to_markdown(self, calendar_data, output_path):
        """Export calendar to readable markdown format"""
        
        md_content = f"""# Social Media Content Calendar

**Brand:** {calendar_data['brand_name']}  
**Niche:** {calendar_data['niche']}  
**Target Audience:** {calendar_data['target_audience']}  
**Period:** {calendar_data['start_date']} to {calendar_data['end_date']}  
**Total Posts:** {calendar_data['total_posts']}

## Content Mix
"""
        
        for content_type, count in calendar_data['content_mix'].items():
            md_content += f"- **{content_type.title()}:** {count} posts\n"
        
        md_content += "\n## Weekly Schedule\n\n"
        
        current_date = None
        for post in calendar_data['calendar']:
            # Add date header if new date
            if post['date'] != current_date:
                current_date = post['date']
                date_obj = datetime.fromisoformat(current_date)
                md_content += f"\n### {date_obj.strftime('%A, %B %d, %Y')}\n\n"
            
            # Add post details
            md_content += f"**{post['time']} - {post['platform'].title()}** ({post['content_type']})\n\n"
            md_content += f"**Topic:** {post['topic']}\n\n"
            md_content += f"**Content:**\n{post['content']}\n\n"
            md_content += f"**Hashtags:** {' '.join(post['hashtags'])}\n\n"
            md_content += f"**Hook:** {post['engagement_hook']}\n\n"
            md_content += "---\n\n"
        
        with open(output_path, 'w') as f:
            f.write(md_content)

def main():
    """CLI for content calendar"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Generate social media content calendar')
    parser.add_argument('brand_name', help='Brand name')
    parser.add_argument('niche', help='Business niche')
    parser.add_argument('target_audience', help='Target audience description')
    parser.add_argument('--platforms', nargs='+', required=True, 
                       choices=['instagram', 'twitter', 'linkedin', 'tiktok'],
                       help='Social media platforms')
    parser.add_argument('--posts-per-week', type=int, default=3, help='Posts per platform per week')
    parser.add_argument('--start-date', help='Start date (YYYY-MM-DD)')
    parser.add_argument('--output', help='Output JSON file path')
    parser.add_argument('--markdown', help='Output markdown file path')
    
    args = parser.parse_args()
    
    calendar = ContentCalendar()
    result = calendar.generate_calendar(
        brand_name=args.brand_name,
        niche=args.niche,
        target_audience=args.target_audience,
        platforms=args.platforms,
        posts_per_week=args.posts_per_week,
        start_date=args.start_date
    )
    
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"Calendar saved to {args.output}")
    
    if args.markdown:
        calendar.export_to_markdown(result, args.markdown)
        print(f"Markdown calendar saved to {args.markdown}")
    
    if not args.output and not args.markdown:
        print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()