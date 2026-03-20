#!/usr/bin/env python3
"""
Social Media Manager - Unified CLI for social media content automation
"""

import os
import sys
import json
import click
from colorama import init, Fore, Style
from dotenv import load_dotenv

# Initialize colorama for cross-platform colored output
init()

# Import our modules
from content_generator import ContentGenerator
from content_calendar import ContentCalendar
from caption_optimizer import CaptionOptimizer
from hashtag_researcher import HashtagResearcher

# Load environment variables
load_dotenv()

class SocialManager:
    """Main class for managing social media automation tools"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            self.error("OpenAI API key not found. Please set OPENAI_API_KEY environment variable.")
            sys.exit(1)
        
        # Initialize components
        self.generator = ContentGenerator(self.api_key)
        self.calendar = ContentCalendar(self.api_key)
        self.optimizer = CaptionOptimizer(self.api_key)
        self.researcher = HashtagResearcher(self.api_key)
    
    def success(self, message):
        """Print success message in green"""
        click.echo(f"{Fore.GREEN}✓ {message}{Style.RESET_ALL}")
    
    def error(self, message):
        """Print error message in red"""
        click.echo(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")
    
    def info(self, message):
        """Print info message in blue"""
        click.echo(f"{Fore.BLUE}ℹ {message}{Style.RESET_ALL}")
    
    def warning(self, message):
        """Print warning message in yellow"""
        click.echo(f"{Fore.YELLOW}⚠ {message}{Style.RESET_ALL}")

# Create the main CLI group
@click.group()
@click.version_option(version="1.0.0", prog_name="Social Media Manager")
@click.pass_context
def cli(ctx):
    """Claude-powered Social Media Manager - Automate content creation and optimization"""
    ctx.ensure_object(dict)
    ctx.obj['manager'] = SocialManager()

@cli.command()
@click.argument('topic')
@click.argument('platform', type=click.Choice(['instagram', 'twitter', 'linkedin', 'tiktok']))
@click.argument('content_type', type=click.Choice(['post', 'caption', 'thread', 'story']))
@click.option('--variations', '-v', default=3, help='Number of content variations to generate')
@click.option('--output', '-o', help='Output file path (JSON)')
@click.pass_context
def generate(ctx, topic, platform, content_type, variations, output):
    """Generate platform-optimized content"""
    manager = ctx.obj['manager']
    
    manager.info(f"Generating {variations} {content_type} variations for {platform} about '{topic}'...")
    
    try:
        result = manager.generator.generate_content(topic, platform, content_type, variations)
        
        if output:
            with open(output, 'w') as f:
                json.dump(result, f, indent=2)
            manager.success(f"Content saved to {output}")
        else:
            # Display formatted output
            click.echo(f"\n{Fore.CYAN}=== CONTENT GENERATED ==={Style.RESET_ALL}")
            click.echo(f"Topic: {result['topic']}")
            click.echo(f"Platform: {result['platform']}")
            click.echo(f"Content Type: {result['content_type']}")
            click.echo(f"Generated: {result['generated_at']}")
            
            for i, variation in enumerate(result['variations'], 1):
                click.echo(f"\n{Fore.YELLOW}--- Variation {i} ---{Style.RESET_ALL}")
                click.echo(f"Content:\n{variation['content']}")
                click.echo(f"\nHashtags: {' '.join(variation['hashtags'])}")
                click.echo(f"Hook: {variation['hook']}")
                click.echo(f"Best Time: {variation['best_time']}")
                click.echo(f"Tips: {variation['engagement_tips']}")
        
    except Exception as e:
        manager.error(f"Failed to generate content: {e}")

@cli.command()
@click.argument('brand_name')
@click.argument('niche')
@click.argument('target_audience')
@click.option('--platforms', '-p', multiple=True, required=True,
              type=click.Choice(['instagram', 'twitter', 'linkedin', 'tiktok']),
              help='Social media platforms (can specify multiple)')
@click.option('--posts-per-week', default=3, help='Posts per platform per week')
@click.option('--start-date', help='Start date (YYYY-MM-DD)')
@click.option('--output', '-o', help='Output file path (JSON)')
@click.option('--markdown', '-m', help='Output markdown file path')
@click.pass_context
def calendar(ctx, brand_name, niche, target_audience, platforms, posts_per_week, start_date, output, markdown):
    """Generate a weekly content calendar"""
    manager = ctx.obj['manager']
    
    manager.info(f"Generating weekly calendar for {brand_name} ({len(platforms)} platforms, {posts_per_week} posts/week)...")
    
    try:
        result = manager.calendar.generate_calendar(
            brand_name=brand_name,
            niche=niche,
            target_audience=target_audience,
            platforms=list(platforms),
            posts_per_week=posts_per_week,
            start_date=start_date
        )
        
        if output:
            with open(output, 'w') as f:
                json.dump(result, f, indent=2)
            manager.success(f"Calendar saved to {output}")
        
        if markdown:
            manager.calendar.export_to_markdown(result, markdown)
            manager.success(f"Markdown calendar saved to {markdown}")
        
        if not output and not markdown:
            # Display summary
            click.echo(f"\n{Fore.CYAN}=== CONTENT CALENDAR ==={Style.RESET_ALL}")
            click.echo(f"Brand: {result['brand_name']}")
            click.echo(f"Period: {result['start_date']} to {result['end_date']}")
            click.echo(f"Total Posts: {result['total_posts']}")
            
            click.echo(f"\n{Fore.YELLOW}Content Mix:{Style.RESET_ALL}")
            for content_type, count in result['content_mix'].items():
                click.echo(f"  {content_type.title()}: {count} posts")
            
            click.echo(f"\n{Fore.YELLOW}Sample Posts:{Style.RESET_ALL}")
            for i, post in enumerate(result['calendar'][:3]):
                click.echo(f"\n{i+1}. {post['date']} {post['time']} - {post['platform'].title()}")
                click.echo(f"   Topic: {post['topic']}")
                click.echo(f"   Content: {post['content'][:100]}...")
        
    except Exception as e:
        manager.error(f"Failed to generate calendar: {e}")

@cli.command()
@click.argument('caption')
@click.argument('platform', type=click.Choice(['instagram', 'twitter', 'linkedin', 'tiktok']))
@click.option('--target-audience', help='Target audience description')
@click.option('--brand-voice', help='Brand voice description')
@click.option('--file', is_flag=True, help='Treat caption as file path')
@click.option('--output', '-o', help='Output file path (JSON)')
@click.pass_context
def optimize(ctx, caption, platform, target_audience, brand_voice, file, output):
    """Optimize a caption for maximum engagement"""
    manager = ctx.obj['manager']
    
    if file:
        try:
            with open(caption, 'r') as f:
                caption_text = f.read().strip()
        except Exception as e:
            manager.error(f"Failed to read file: {e}")
            return
    else:
        caption_text = caption
    
    manager.info(f"Optimizing caption for {platform}...")
    
    try:
        result = manager.optimizer.optimize_caption(
            caption_text, platform, target_audience, brand_voice
        )
        
        if output:
            with open(output, 'w') as f:
                json.dump(result, f, indent=2)
            manager.success(f"Optimization saved to {output}")
        else:
            # Display formatted output
            click.echo(f"\n{Fore.CYAN}=== CAPTION OPTIMIZATION ==={Style.RESET_ALL}")
            click.echo(f"Platform: {result['platform']}")
            click.echo(f"Engagement Score: {result['engagement_score']}/100")
            
            click.echo(f"\n{Fore.YELLOW}Original Caption:{Style.RESET_ALL}")
            click.echo(result['original_caption'])
            
            click.echo(f"\n{Fore.GREEN}Optimized Caption:{Style.RESET_ALL}")
            click.echo(result['optimized_caption'])
            
            click.echo(f"\n{Fore.YELLOW}Hashtags:{Style.RESET_ALL}")
            click.echo(' '.join(result['hashtags']))
            
            click.echo(f"\n{Fore.YELLOW}Optimization Notes:{Style.RESET_ALL}")
            click.echo(result['optimization_notes'])
        
    except Exception as e:
        manager.error(f"Failed to optimize caption: {e}")

@cli.command()
@click.argument('niche')
@click.option('--topic', help='Specific topic (optional)')
@click.option('--platform', default='instagram', 
              type=click.Choice(['instagram', 'twitter', 'linkedin', 'tiktok']),
              help='Social media platform')
@click.option('--context', help='Additional context for research')
@click.option('--output', '-o', help='Output file path (JSON)')
@click.pass_context
def hashtags(ctx, niche, topic, platform, context, output):
    """Research and categorize hashtags"""
    manager = ctx.obj['manager']
    
    manager.info(f"Researching hashtags for {niche} on {platform}...")
    
    try:
        result = manager.researcher.research_hashtags(niche, topic, platform, context)
        
        if output:
            with open(output, 'w') as f:
                json.dump(result, f, indent=2)
            manager.success(f"Hashtag research saved to {output}")
        else:
            # Display formatted output
            click.echo(f"\n{Fore.CYAN}=== HASHTAG RESEARCH ==={Style.RESET_ALL}")
            click.echo(f"Niche: {result['niche']}")
            click.echo(f"Platform: {result['platform']}")
            if result['topic']:
                click.echo(f"Topic: {result['topic']}")
            
            click.echo(f"\n{Fore.YELLOW}Categorized Hashtags:{Style.RESET_ALL}")
            for category, hashtags in result['hashtag_categories'].items():
                if hashtags:
                    click.echo(f"\n{category.replace('_', ' ').title()}:")
                    click.echo(' '.join(hashtags))
            
            click.echo(f"\n{Fore.YELLOW}Optimized Sets:{Style.RESET_ALL}")
            for set_name, hashtags in result['optimized_sets'].items():
                if hashtags:
                    click.echo(f"\n{set_name.replace('_', ' ').title()}:")
                    click.echo(' '.join(hashtags))
        
    except Exception as e:
        manager.error(f"Failed to research hashtags: {e}")

@cli.command()
@click.option('--check-key', is_flag=True, help='Check if OpenAI API key is configured')
@click.pass_context
def status(ctx, check_key):
    """Check system status and configuration"""
    manager = ctx.obj['manager']
    
    click.echo(f"\n{Fore.CYAN}=== SYSTEM STATUS ==={Style.RESET_ALL}")
    
    # Check API key
    if manager.api_key and manager.api_key != 'placeholder_key_for_testing':
        manager.success("OpenAI API key configured")
    else:
        manager.warning("OpenAI API key not properly configured")
    
    # Check components
    components = [
        ("Content Generator", manager.generator),
        ("Content Calendar", manager.calendar),
        ("Caption Optimizer", manager.optimizer),
        ("Hashtag Researcher", manager.researcher)
    ]
    
    click.echo(f"\n{Fore.YELLOW}Components:{Style.RESET_ALL}")
    for name, component in components:
        if component:
            manager.success(f"{name} initialized")
        else:
            manager.error(f"{name} failed to initialize")
    
    if check_key and manager.api_key and manager.api_key != 'placeholder_key_for_testing':
        # Test API connection
        manager.info("Testing API connection...")
        try:
            # Simple test call
            test_result = manager.generator.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=5
            )
            manager.success("API connection successful")
        except Exception as e:
            manager.error(f"API connection failed: {e}")
    elif check_key:
        manager.warning("Cannot test API connection - no valid API key configured")

if __name__ == '__main__':
    cli()