#!/usr/bin/env python3
"""
Test run for Social Media Manager - Generate sample content without API calls
"""

import json
import os
from datetime import datetime, timedelta

def create_sample_calendar():
    """Create a sample calendar for testing purposes"""
    
    start_date = datetime(2024, 3, 11).date()
    end_date = start_date + timedelta(days=6)
    
    # Sample content calendar data
    calendar_data = {
        "brand_name": "BeginnerAI",
        "niche": "AI Education",
        "target_audience": "AI beginners",
        "platforms": ["instagram", "twitter", "linkedin"],
        "posts_per_week": 3,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "content_mix": {
            "educational": 4,
            "entertaining": 2,
            "promotional": 2,
            "engagement": 1
        },
        "total_posts": 9,
        "calendar": [
            {
                "id": "2024-03-11_instagram_0",
                "date": "2024-03-11",
                "time": "08:00",
                "platform": "instagram",
                "content_type": "educational",
                "topic": "What is Artificial Intelligence?",
                "description": "Beginner-friendly explanation of AI fundamentals",
                "content": "🤖 What is AI? Let's break it down!\n\nAI (Artificial Intelligence) is technology that enables machines to simulate human intelligence. Think of it as teaching computers to:\n\n✅ Learn from data\n✅ Recognize patterns \n✅ Make decisions\n✅ Solve problems\n\nFrom your phone's voice assistant to Netflix recommendations - AI is everywhere!\n\nWhat AI application amazes you most? 👇",
                "hashtags": ["#ArtificialIntelligence", "#AI", "#MachineLearning", "#TechEducation", "#BeginnerAI", "#AIBasics", "#Technology", "#Innovation", "#DigitalLiteracy", "#FutureOfWork"],
                "engagement_hook": "Ever wondered how your phone understands what you're saying?"
            },
            {
                "id": "2024-03-11_twitter_0",
                "date": "2024-03-11",
                "time": "12:00",
                "platform": "twitter",
                "content_type": "entertaining",
                "topic": "AI in Daily Life",
                "description": "Fun examples of AI we use every day",
                "content": "🧠 AI is already part of your daily routine!\n\n• Your alarm = AI weather predictions\n• Morning coffee = AI supply chain optimization \n• Commute = AI traffic routing\n• Work emails = AI spam filtering\n• Lunch order = AI delivery optimization\n\nWe're living in the future! 🚀",
                "hashtags": ["#AI", "#DailyLife", "#Technology"],
                "engagement_hook": "AI is everywhere - you just don't notice it!"
            },
            {
                "id": "2024-03-11_linkedin_0",
                "date": "2024-03-11",
                "time": "17:00",
                "platform": "linkedin",
                "content_type": "professional",
                "topic": "AI Skills for Career Growth",
                "description": "Professional development in the age of AI",
                "content": "🚀 5 AI Skills That Will Boost Your Career in 2024\n\nAs AI transforms industries, these skills are becoming essential:\n\n1. **Prompt Engineering** - Communicate effectively with AI tools\n2. **Data Literacy** - Understand and interpret AI outputs\n3. **AI Ethics** - Navigate responsible AI implementation\n4. **Process Automation** - Identify AI enhancement opportunities\n5. **Collaborative Intelligence** - Work alongside AI systems\n\nThe future belongs to humans who can effectively collaborate with AI. Which skill will you develop first?\n\n#AI #CareerDevelopment #FutureOfWork #ProfessionalGrowth #Innovation",
                "hashtags": ["#AI", "#CareerDevelopment", "#FutureOfWork", "#ProfessionalGrowth", "#Innovation"],
                "engagement_hook": "The AI revolution isn't about replacing humans - it's about empowering them"
            },
            {
                "id": "2024-03-12_instagram_0",
                "date": "2024-03-12",
                "time": "12:00",
                "platform": "instagram",
                "content_type": "educational",
                "topic": "Machine Learning vs AI",
                "description": "Clarifying the difference between AI and ML",
                "content": "🤔 AI vs Machine Learning - What's the difference?\n\nThink of it like this:\n🧠 **AI** = The big umbrella (making machines smart)\n⚙️ **Machine Learning** = One way to achieve AI (learning from data)\n\nAnalogy: AI is like \"cooking\", Machine Learning is like \"following recipes\"\n\n📊 ML uses data to improve performance\n🎯 AI focuses on mimicking human intelligence\n\nBoth are changing our world, one algorithm at a time!\n\nWhat questions do you have about AI? 💭",
                "hashtags": ["#AI", "#MachineLearning", "#TechEducation", "#AIBasics", "#DataScience", "#Technology", "#Learning", "#BeginnerAI", "#Innovation", "#TechExplained"],
                "engagement_hook": "Confused about AI vs ML? You're not alone!"
            },
            {
                "id": "2024-03-12_twitter_0",
                "date": "2024-03-12",
                "time": "15:00",
                "platform": "twitter",
                "content_type": "engagement",
                "topic": "AI Predictions Poll",
                "description": "Interactive poll about AI future predictions",
                "content": "🔮 Quick poll: Which AI breakthrough do you think will happen first?\n\nA) Fully autonomous cars everywhere\nB) AI personal assistants that truly understand context\nC) AI that can write entire movies\nD) AI teachers in every classroom\n\nVote below! 👇",
                "hashtags": ["#AI", "#FutureTech", "#Poll"],
                "engagement_hook": "Let's predict the future together!"
            },
            {
                "id": "2024-03-12_linkedin_0",
                "date": "2024-03-12",
                "time": "19:00",
                "platform": "linkedin",
                "content_type": "educational",
                "topic": "AI Implementation in Business",
                "description": "Practical guide for businesses adopting AI",
                "content": "💼 How to Start Your AI Journey in Business (Without Breaking the Bank)\n\nMany companies think AI requires massive investment. Here's how to start small and scale:\n\n**Phase 1: Automate Simple Tasks**\n• Email sorting and responses\n• Data entry and processing\n• Basic customer service queries\n\n**Phase 2: Enhance Decision Making**\n• Predictive analytics for inventory\n• Customer behavior insights\n• Market trend analysis\n\n**Phase 3: Innovation**\n• Product recommendations\n• Personalized experiences\n• Advanced automation\n\n💡 Start with one use case, measure results, then expand.\n\nWhat's your company's biggest AI opportunity?\n\n#AI #BusinessStrategy #Innovation #DigitalTransformation #Automation",
                "hashtags": ["#AI", "#BusinessStrategy", "#Innovation", "#DigitalTransformation", "#Automation"],
                "engagement_hook": "AI adoption doesn't have to be overwhelming"
            },
            {
                "id": "2024-03-13_instagram_0",
                "date": "2024-03-13",
                "time": "08:00",
                "platform": "instagram",
                "content_type": "entertaining",
                "topic": "AI Myths vs Reality",
                "description": "Debunking common AI misconceptions",
                "content": "🎭 AI Myths vs Reality - Let's bust some misconceptions!\n\n❌ **MYTH**: AI will take over the world\n✅ **REALITY**: AI is a tool that needs human guidance\n\n❌ **MYTH**: AI is only for tech companies  \n✅ **REALITY**: Every industry can benefit from AI\n\n❌ **MYTH**: You need a PhD to understand AI\n✅ **REALITY**: AI concepts are accessible to everyone\n\n❌ **MYTH**: AI always gets things right\n✅ **REALITY**: AI makes mistakes and needs oversight\n\nKnowledge beats fear every time! 💪\n\nWhat AI myth did you used to believe? 😅",
                "hashtags": ["#AI", "#TechMyths", "#AIEducation", "#TechFacts", "#Innovation", "#Technology", "#Learning", "#BeginnerAI", "#AIBasics", "#DigitalLiteracy"],
                "engagement_hook": "Time to separate AI fact from fiction!"
            },
            {
                "id": "2024-03-13_twitter_0",
                "date": "2024-03-13",
                "time": "12:00",
                "platform": "twitter",
                "content_type": "promotional",
                "topic": "BeginnerAI Resources",
                "description": "Promoting AI learning resources",
                "content": "📚 New to AI? Here are 3 free resources to get started:\n\n1. Coursera's ML for Everyone (Andrew Ng)\n2. YouTube: 3Blue1Brown's Neural Networks series\n3. Khan Academy's Intro to Programming\n\nStart your AI journey today! 🚀\n\n#AILearning #FreeResources #TechEducation",
                "hashtags": ["#AILearning", "#FreeResources", "#TechEducation"],
                "engagement_hook": "Ready to dive into AI? Start here:"
            },
            {
                "id": "2024-03-13_linkedin_0",
                "date": "2024-03-13",
                "time": "17:00",
                "platform": "linkedin",
                "content_type": "promotional",
                "topic": "AI Ethics in Business",
                "description": "Promoting responsible AI practices",
                "content": "⚖️ Building Ethical AI: A Business Imperative\n\nAs AI becomes integral to business operations, ethical considerations can't be an afterthought.\n\n**Key Principles for Ethical AI:**\n\n🔍 **Transparency** - Users should understand how AI affects them\n⚖️ **Fairness** - Eliminate bias in AI decision-making\n🔒 **Privacy** - Protect user data throughout AI processes\n🎯 **Accountability** - Clear responsibility for AI outcomes\n🌍 **Societal Benefit** - Consider broader impact on communities\n\n**Actionable Steps:**\n• Conduct regular AI bias audits\n• Establish clear AI governance policies\n• Train teams on ethical AI principles\n• Include diverse perspectives in AI development\n\nEthical AI isn't just the right thing to do—it's good business. Companies with strong ethical AI practices build more trust, reduce risks, and create sustainable competitive advantages.\n\nHow is your organization approaching AI ethics?\n\n#AIEthics #ResponsibleAI #BusinessEthics #Innovation #Leadership",
                "hashtags": ["#AIEthics", "#ResponsibleAI", "#BusinessEthics", "#Innovation", "#Leadership"],
                "engagement_hook": "Ethical AI isn't optional—it's essential"
            }
        ],
        "generated_at": datetime.now().isoformat()
    }
    
    return calendar_data

def create_sample_markdown(calendar_data):
    """Create markdown version of the calendar"""
    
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
    
    return md_content

def main():
    # Create output directory
    os.makedirs('output', exist_ok=True)
    
    print("🚀 Generating sample content calendar for BeginnerAI...")
    
    # Generate sample calendar
    calendar_data = create_sample_calendar()
    
    # Save JSON version
    json_path = 'output/sample_calendar.json'
    with open(json_path, 'w') as f:
        json.dump(calendar_data, f, indent=2)
    
    print(f"✅ Sample calendar saved to {json_path}")
    
    # Save markdown version
    md_content = create_sample_markdown(calendar_data)
    md_path = 'output/sample_calendar.md'
    with open(md_path, 'w') as f:
        f.write(md_content)
    
    print(f"✅ Markdown calendar saved to {md_path}")
    
    # Display summary
    print(f"\n📊 Calendar Summary:")
    print(f"   Brand: {calendar_data['brand_name']}")
    print(f"   Platforms: {', '.join(calendar_data['platforms'])}")
    print(f"   Period: {calendar_data['start_date']} to {calendar_data['end_date']}")
    print(f"   Total posts: {calendar_data['total_posts']}")
    
    print(f"\n📈 Content Mix:")
    for content_type, count in calendar_data['content_mix'].items():
        print(f"   {content_type.title()}: {count} posts")
    
    print(f"\n✨ Sample posts generated for Instagram, Twitter, and LinkedIn!")
    print(f"   Check the output/ folder for detailed calendar files.")

if __name__ == '__main__':
    main()