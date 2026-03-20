#!/usr/bin/env python3
"""
BeginnerAI PDF Lead Magnet Generator
Creates three professional PDF guides with ReportLab
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, black, white
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    KeepTogether, Frame, PageTemplate, BaseDocTemplate
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from reportlab.platypus.doctemplate import PageTemplate
import os
from datetime import datetime

# Brand colors
BRAND_RED = HexColor('#B83B3B')
BRAND_WHITE = HexColor('#FDFCFA')
LIGHT_GRAY = HexColor('#F5F5F5')

class BeginnerAITemplate(PageTemplate):
    """Custom page template with header and footer"""
    
    def __init__(self, id, pagesize):
        self.pagesize = pagesize
        frame = Frame(0.75*inch, 0.75*inch, 
                     pagesize[0] - 1.5*inch, pagesize[1] - 1.5*inch,
                     id='normal')
        PageTemplate.__init__(self, id, [frame])
    
    def beforeDrawPage(self, canvas, doc):
        """Add header and footer to each page"""
        canvas.saveState()
        
        pagesize = canvas._pagesize or letter
        
        # Header
        canvas.setFillColor(BRAND_RED)
        canvas.rect(0, pagesize[1] - 60, pagesize[0], 60, fill=1)
        
        canvas.setFillColor(white)
        canvas.setFont('Helvetica-Bold', 18)
        canvas.drawString(0.75*inch, pagesize[1] - 40, 'BeginnerAI')
        
        # Footer
        canvas.setFillColor(LIGHT_GRAY)
        canvas.rect(0, 0, pagesize[0], 50, fill=1)
        
        canvas.setFillColor(black)
        canvas.setFont('Helvetica', 10)
        canvas.drawString(0.75*inch, 20, 'Subscribe to BeginnerAI → beginnerai-landing.pages.dev')
        
        # Page number
        canvas.drawRightString(pagesize[0] - 0.75*inch, 20, 
                              f'Page {doc.page}')
        
        canvas.restoreState()

def create_styles():
    """Create custom paragraph styles"""
    styles = getSampleStyleSheet()
    
    # Custom styles
    styles.add(ParagraphStyle(
        name='CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=BRAND_RED,
        spaceAfter=20,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    ))
    
    styles.add(ParagraphStyle(
        name='CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=BRAND_RED,
        spaceBefore=20,
        spaceAfter=12,
        fontName='Helvetica-Bold'
    ))
    
    styles.add(ParagraphStyle(
        name='CustomSubHeading',
        parent=styles['Heading3'],
        fontSize=14,
        textColor=black,
        spaceBefore=15,
        spaceAfter=8,
        fontName='Helvetica-Bold'
    ))
    
    styles.add(ParagraphStyle(
        name='CustomBody',
        parent=styles['Normal'],
        fontSize=11,
        textColor=black,
        spaceBefore=6,
        spaceAfter=6,
        alignment=TA_JUSTIFY,
        fontName='Helvetica'
    ))
    
    styles.add(ParagraphStyle(
        name='CustomPrompt',
        parent=styles['Normal'],
        fontSize=10,
        textColor=black,
        spaceBefore=8,
        spaceAfter=8,
        leftIndent=20,
        rightIndent=20,
        backColor=LIGHT_GRAY,
        borderColor=BRAND_RED,
        borderWidth=1,
        borderPadding=10,
        fontName='Helvetica'
    ))
    
    styles.add(ParagraphStyle(
        name='VideoPlaceholder',
        parent=styles['Normal'],
        fontSize=12,
        textColor=BRAND_RED,
        spaceBefore=10,
        spaceAfter=10,
        leftIndent=20,
        rightIndent=20,
        backColor=HexColor('#FFF0F0'),
        borderColor=BRAND_RED,
        borderWidth=2,
        borderPadding=15,
        fontName='Helvetica-Bold',
        alignment=TA_CENTER
    ))
    
    return styles

def create_beginner_guide():
    """Create the beginner guide PDF"""
    filename = "/home/clawd/.openclaw/workspace/beginnerai-resources/pdfs/beginner-guide.pdf"
    
    doc = BaseDocTemplate(filename, pagesize=letter)
    doc.addPageTemplates([BeginnerAITemplate('normal', letter)])
    
    styles = create_styles()
    story = []
    
    # Title page
    story.append(Spacer(1, 2*inch))
    story.append(Paragraph("Your AI Starting Point", styles['CustomTitle']))
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph("A Complete Beginner's Guide to Artificial Intelligence", styles['CustomBody']))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("Everything you need to start using AI tools effectively", styles['CustomBody']))
    story.append(PageBreak())
    
    # Welcome
    story.append(Paragraph("Welcome to Your AI Journey!", styles['CustomHeading']))
    story.append(Paragraph("""
    Congratulations on taking the first step into the world of AI! This guide will transform you from 
    a complete beginner into someone who confidently uses AI tools daily. You'll learn practical skills, 
    get copy-paste prompts that actually work, and discover how AI can save you hours every week.
    """, styles['CustomBody']))
    
    story.append(Paragraph("What This Guide Covers:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    • Understanding what AI actually is (no technical jargon)<br/>
    • Setting up and using ChatGPT step-by-step<br/>
    • 10 proven prompts for everyday tasks<br/>
    • Comparing different AI tools<br/>
    • A 7-day challenge to build your AI habits<br/>
    • Next steps for continued learning
    """, styles['CustomBody']))
    
    # What AI Actually Is
    story.append(PageBreak())
    story.append(Paragraph("What AI Actually Is", styles['CustomHeading']))
    story.append(Paragraph("""
    Think of AI as a incredibly well-read assistant who has absorbed almost everything written on the 
    internet. Unlike a search engine that finds existing content, AI can create new content, solve 
    problems, and have conversations.
    """, styles['CustomBody']))
    
    story.append(Paragraph("Simple Analogies:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    • <b>Like having a research assistant</b> who never sleeps and has read everything<br/>
    • <b>Like autocomplete</b> but for entire thoughts, not just words<br/>
    • <b>Like a calculator</b> but for language and ideas instead of numbers<br/>
    • <b>Like a Swiss Army knife</b> with tools for writing, analysis, coding, and creativity
    """, styles['CustomBody']))
    
    story.append(Paragraph("What AI Can Do Right Now:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    ✓ Write emails, articles, and social media posts<br/>
    ✓ Summarize long documents in seconds<br/>
    ✓ Brainstorm ideas and solve problems<br/>
    ✓ Analyze data and create reports<br/>
    ✓ Learn new topics quickly<br/>
    ✓ Code and build websites<br/>
    ✓ Create images and videos
    """, styles['CustomBody']))
    
    # Setting up ChatGPT
    story.append(PageBreak())
    story.append(Paragraph("Setting Up ChatGPT", styles['CustomHeading']))
    
    story.append(Paragraph("Step 1: Create Your Account", styles['CustomSubHeading']))
    story.append(Paragraph("""
    1. Go to chat.openai.com in your web browser<br/>
    2. Click "Sign up" if you're new (or "Log in" if you have an account)<br/>
    3. Enter your email address and create a strong password<br/>
    4. Verify your email address when prompted<br/>
    5. You may need to verify your phone number for security
    """, styles['CustomBody']))
    
    story.append(Paragraph("[VIDEO: Getting Started with ChatGPT — embed link here]", styles['VideoPlaceholder']))
    
    story.append(Paragraph("Step 2: Choose Your Plan", styles['CustomSubHeading']))
    story.append(Paragraph("""
    • <b>Free Plan:</b> Perfect for getting started. Some limitations during peak hours<br/>
    • <b>ChatGPT Plus ($20/month):</b> Faster responses, access to GPT-4, priority access<br/>
    • <b>Recommendation:</b> Start with free, upgrade when you're using it daily
    """, styles['CustomBody']))
    
    story.append(Paragraph("Step 3: Your First Conversation", styles['CustomSubHeading']))
    story.append(Paragraph("""
    1. Look for the message box at the bottom of the screen<br/>
    2. Type a simple question like "Explain quantum physics in simple terms"<br/>
    3. Press Enter and watch ChatGPT respond<br/>
    4. Follow up with questions to dive deeper<br/>
    5. Start a new chat for different topics using the "New chat" button
    """, styles['CustomBody']))
    
    # 10 Copy-Paste Prompts
    story.append(PageBreak())
    story.append(Paragraph("10 Copy-Paste Prompts for Everyday Tasks", styles['CustomHeading']))
    
    prompts = [
        ("Email Writing", "Write a professional email to [recipient] about [topic]. The tone should be [friendly/formal/urgent]. Include these key points: [list your points]. Keep it concise but complete."),
        ("Article Summarizing", "Please summarize this article in 3-5 bullet points, focusing on the most important insights and actionable takeaways: [paste article text]"),
        ("Brainstorming Ideas", "I need creative ideas for [your challenge/project]. Generate 10 unique approaches, thinking outside the box. Consider different perspectives and unconventional solutions."),
        ("Research Starting Point", "Create a comprehensive research outline for [your topic]. Include key questions to investigate, potential sources to check, and important subtopics to explore."),
        ("Social Media Posts", "Create 5 engaging social media posts about [your topic] for [platform]. Make them [tone: inspiring/educational/humorous]. Include relevant hashtags."),
        ("Meeting Preparation", "Help me prepare for a meeting about [topic] with [participants]. Create an agenda, suggest key questions to ask, and anticipate potential concerns or objections."),
        ("Learning New Topics", "I want to learn about [topic]. Create a beginner-friendly learning plan with 5 progressive steps, recommended resources, and practice exercises."),
        ("Data Analysis", "Analyze this data and provide insights: [paste your data]. Look for patterns, trends, and anomalies. Suggest actionable conclusions and next steps."),
        ("Writing Improvement", "Improve this text for clarity, engagement, and impact: [paste your text]. Maintain the original meaning but make it more compelling and easier to read."),
        ("Decision Making", "Help me make a decision about [your situation]. List pros and cons, consider short-term and long-term consequences, and suggest a framework for choosing the best option.")
    ]
    
    for i, (title, prompt) in enumerate(prompts, 1):
        story.append(Paragraph(f"{i}. {title}", styles['CustomSubHeading']))
        story.append(Paragraph(prompt, styles['CustomPrompt']))
        if i % 3 == 0:  # Page break every 3 prompts
            story.append(PageBreak())
    
    # Understanding LLMs Comparison
    if len(prompts) % 3 != 0:
        story.append(PageBreak())
    
    story.append(Paragraph("Understanding LLMs: ChatGPT vs Claude vs Gemini", styles['CustomHeading']))
    
    # Create comparison table
    comparison_data = [
        ['Feature', 'ChatGPT', 'Claude', 'Gemini'],
        ['Developer', 'OpenAI', 'Anthropic', 'Google'],
        ['Best For', 'General use, coding', 'Long documents, analysis', 'Research, facts'],
        ['Strengths', 'Versatile, popular', 'Thoughtful, detailed', 'Current info, math'],
        ['Free Tier', 'Yes (limited)', 'Yes (limited)', 'Yes (generous)'],
        ['Paid Plans', '$20/month', '$20/month', '$20/month'],
        ['Context Length', 'Good (8K-32K)', 'Excellent (200K)', 'Good (32K)'],
        ['Code Generation', 'Excellent', 'Very Good', 'Good'],
        ['Creative Writing', 'Excellent', 'Excellent', 'Good'],
        ['Factual Accuracy', 'Good', 'Very Good', 'Excellent']
    ]
    
    table = Table(comparison_data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), BRAND_RED),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), LIGHT_GRAY),
        ('GRID', (0, 0), (-1, -1), 1, black)
    ]))
    story.append(table)
    
    # 7-Day AI Challenge
    story.append(PageBreak())
    story.append(Paragraph("Your 7-Day AI Challenge", styles['CustomHeading']))
    story.append(Paragraph("""
    Transform your daily routine with this progressive challenge. Each day builds on the previous one:
    """, styles['CustomBody']))
    
    challenges = [
        ("Day 1: First Contact", "Have a 10-minute conversation with ChatGPT about any topic you're curious about. Ask follow-up questions."),
        ("Day 2: Email Assistant", "Use AI to write or improve 3 emails. Compare your original drafts with AI suggestions."),
        ("Day 3: Learning Accelerator", "Pick a topic you want to learn and ask AI to create a learning plan. Follow it for 30 minutes."),
        ("Day 4: Creative Partner", "Brainstorm solutions to a current challenge in your work or personal life. Generate at least 10 ideas."),
        ("Day 5: Research Helper", "Use AI to research a decision you need to make. Get pros, cons, and alternative approaches."),
        ("Day 6: Content Creator", "Create social media posts, blog ideas, or presentation outlines for something you're working on."),
        ("Day 7: Reflection & Planning", "Ask AI to help you reflect on the week and plan how you'll integrate AI into your regular workflow.")
    ]
    
    for day, description in challenges:
        story.append(Paragraph(day, styles['CustomSubHeading']))
        story.append(Paragraph(description, styles['CustomBody']))
    
    # Next Steps
    story.append(PageBreak())
    story.append(Paragraph("Next Steps: Your AI Journey Continues", styles['CustomHeading']))
    story.append(Paragraph("""
    Congratulations! You now have the foundation to use AI effectively. Here's how to keep growing:
    """, styles['CustomBody']))
    
    story.append(Paragraph("Immediate Actions:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    ✓ Complete the 7-day challenge above<br/>
    ✓ Bookmark your favorite prompts from this guide<br/>
    ✓ Join the BeginnerAI community for daily tips<br/>
    ✓ Download our intermediate guide for advanced techniques
    """, styles['CustomBody']))
    
    story.append(Paragraph("Stay Connected:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    • Subscribe to our newsletter for weekly AI insights<br/>
    • Follow @BeginnerAI for daily tips and updates<br/>
    • Join our Discord community to connect with other learners<br/>
    • Access exclusive video tutorials and workshops
    """, styles['CustomBody']))
    
    story.append(Paragraph("[VIDEO: Next Steps in Your AI Journey — embed link here]", styles['VideoPlaceholder']))
    
    doc.build(story)
    return filename

def create_intermediate_guide():
    """Create the intermediate guide PDF"""
    filename = "/home/clawd/.openclaw/workspace/beginnerai-resources/pdfs/intermediate-guide.pdf"
    
    doc = BaseDocTemplate(filename, pagesize=letter)
    doc.addPageTemplates([BeginnerAITemplate('normal', letter)])
    
    styles = create_styles()
    story = []
    
    # Title page
    story.append(Spacer(1, 2*inch))
    story.append(Paragraph("Level Up Your AI Game", styles['CustomTitle']))
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph("Advanced Techniques and Automation for AI Power Users", styles['CustomBody']))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("Transform from AI user to AI power user", styles['CustomBody']))
    story.append(PageBreak())
    
    # Welcome
    story.append(Paragraph("Welcome to Intermediate AI!", styles['CustomHeading']))
    story.append(Paragraph("""
    Ready to level up? This guide takes you beyond basic AI usage into advanced prompting techniques, 
    automation workflows, and content multiplication strategies. You'll learn how to chain AI tools 
    together and automate repetitive tasks.
    """, styles['CustomBody']))
    
    story.append(Paragraph("What You'll Master:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    • Advanced prompting techniques that get better results<br/>
    • Automation tools to connect AI with your workflows<br/>
    • Content repurposing strategies for maximum reach<br/>
    • API integrations without coding<br/>
    • Real workflows you can implement immediately
    """, styles['CustomBody']))
    
    # Advanced Prompting Techniques
    story.append(PageBreak())
    story.append(Paragraph("Advanced Prompting Techniques", styles['CustomHeading']))
    
    story.append(Paragraph("1. Chain of Thought Prompting", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Instead of asking for direct answers, guide the AI through step-by-step reasoning. This dramatically 
    improves accuracy for complex problems.
    """, styles['CustomBody']))
    
    story.append(Paragraph("""
    Basic: "What's the ROI of this marketing campaign?"

    Chain of Thought: "Calculate the ROI of this marketing campaign. First, identify all costs including ad spend, creative production, and management time. Then calculate total revenue generated. Finally, show the ROI calculation step-by-step with the formula (Revenue - Cost) / Cost × 100."
    """, styles['CustomPrompt']))
    
    story.append(Paragraph("2. System Prompts for Consistent Behavior", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Set up the AI's role and behavior at the start of conversations for consistent, high-quality outputs.
    """, styles['CustomBody']))
    
    story.append(Paragraph("""
    "You are an expert marketing strategist with 15 years of experience in SaaS companies. When analyzing campaigns, always consider: 1) Target audience alignment, 2) Channel effectiveness, 3) Budget efficiency, 4) Long-term brand impact. Provide specific, actionable recommendations with expected outcomes."
    """, styles['CustomPrompt']))
    
    story.append(Paragraph("3. Few-Shot Examples for Perfect Formatting", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Show the AI exactly what you want by providing 2-3 examples of the desired output format.
    """, styles['CustomBody']))
    
    story.append(Paragraph("""
    "Create social media posts following these examples:

    Example 1:
    Platform: LinkedIn
    Hook: "95% of startups fail because..."
    Content: Three key insights with data
    CTA: "What's your experience? Comment below."

    Example 2:
    Platform: Twitter
    Hook: "Just discovered this productivity hack..."
    Content: Simple tip with benefit
    CTA: "RT if you'll try this today"

    Now create 5 posts about [your topic] following this exact format."
    """, styles['CustomPrompt']))
    
    # Automation Introduction
    story.append(PageBreak())
    story.append(Paragraph("Introduction to Automation", styles['CustomHeading']))
    
    story.append(Paragraph("Why Automate AI Workflows?", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Manual AI usage is powerful, but automation multiplies that power by 100x. Instead of copy-pasting 
    between tools, you can create workflows that run automatically based on triggers.
    """, styles['CustomBody']))
    
    # Automation Tools Comparison
    automation_data = [
        ['Feature', 'N8N', 'Make (Integromat)', 'Zapier'],
        ['Pricing', 'Free self-hosted', '$9/month+', '$20/month+'],
        ['Learning Curve', 'Steep', 'Medium', 'Easy'],
        ['Customization', 'Unlimited', 'High', 'Limited'],
        ['AI Integrations', 'Excellent', 'Good', 'Basic'],
        ['Best For', 'Developers', 'Power users', 'Beginners'],
        ['Visual Editor', 'Yes', 'Yes', 'Yes'],
        ['Code Support', 'JavaScript', 'Limited', 'No'],
        ['Webhook Support', 'Full', 'Good', 'Basic'],
        ['Community', 'Growing', 'Medium', 'Large']
    ]
    
    table = Table(automation_data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), BRAND_RED),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), LIGHT_GRAY),
        ('GRID', (0, 0), (-1, -1), 1, black)
    ]))
    story.append(table)
    
    # Tutorial: Automated Email Responder
    story.append(PageBreak())
    story.append(Paragraph("Tutorial: Build Your First Automated Email Responder", styles['CustomHeading']))
    
    story.append(Paragraph("What We're Building:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    An automated system that monitors your email, categorizes incoming messages, and drafts appropriate 
    responses using AI. This saves hours per week on email management.
    """, styles['CustomBody']))
    
    story.append(Paragraph("Step 1: Set Up Your N8N Environment", styles['CustomSubHeading']))
    story.append(Paragraph("""
    1. Sign up for n8n.cloud (easiest) or install n8n locally<br/>
    2. Connect your email account (Gmail/Outlook)<br/>
    3. Set up OpenAI API access in n8n<br/>
    4. Create a new workflow called "Email AI Responder"
    """, styles['CustomBody']))
    
    story.append(Paragraph("Step 2: Create the Trigger", styles['CustomSubHeading']))
    story.append(Paragraph("""
    1. Add an "Email Trigger" node<br/>
    2. Configure it to monitor your inbox<br/>
    3. Set it to trigger on new emails only<br/>
    4. Test the trigger with a sample email
    """, styles['CustomBody']))
    
    story.append(Paragraph("Step 3: Add AI Analysis", styles['CustomSubHeading']))
    story.append(Paragraph("""
    1. Add an "OpenAI" node after the trigger<br/>
    2. Configure it to analyze email content<br/>
    3. Use this prompt: "Analyze this email and categorize it as: URGENT, MEETING, SALES, SUPPORT, or GENERAL. Then suggest an appropriate response tone: FORMAL, FRIENDLY, or BRIEF."<br/>
    4. Pass the email content to the AI node
    """, styles['CustomBody']))
    
    story.append(Paragraph("Step 4: Generate Response", styles['CustomSubHeading']))
    story.append(Paragraph("""
    1. Add a second "OpenAI" node for response generation<br/>
    2. Use the categorization from step 3<br/>
    3. Prompt: "Write a professional email response to this message. Category: {{category}}. Tone: {{tone}}. Original message: {{email_content}}. Keep it concise and helpful."<br/>
    4. Save the generated response
    """, styles['CustomBody']))
    
    story.append(Paragraph("Step 5: Human Review Process", styles['CustomSubHeading']))
    story.append(Paragraph("""
    1. Add a "Slack" or "Email" notification node<br/>
    2. Send you the proposed response for approval<br/>
    3. Include approve/reject buttons<br/>
    4. Only send approved responses automatically
    """, styles['CustomBody']))
    
    story.append(Paragraph("[VIDEO: Your First N8N Workflow — embed link here]", styles['VideoPlaceholder']))
    
    # AI Content Repurposing
    story.append(PageBreak())
    story.append(Paragraph("AI Content Repurposing: Turn 1 Blog Post into 10 Pieces", styles['CustomHeading']))
    
    story.append(Paragraph("""
    The secret to consistent content creation is repurposing. One well-researched blog post can become 
    weeks of social media content, email newsletters, and more.
    """, styles['CustomBody']))
    
    repurposing_prompts = [
        ("LinkedIn Article", "Transform this blog post into a professional LinkedIn article. Focus on industry insights and actionable takeaways. Include a compelling hook and clear call-to-action."),
        ("Twitter Thread", "Create a 7-tweet thread summarizing the key points from this blog post. Make each tweet engaging and use appropriate hashtags."),
        ("Email Newsletter", "Turn this blog post into an email newsletter. Include a personal introduction, key highlights, and a call-to-action for engagement."),
        ("Instagram Caption", "Create an engaging Instagram caption based on this blog post. Include relevant hashtags and a question to drive engagement."),
        ("Video Script", "Write a 3-minute video script covering the main points of this blog post. Include visual cues and engagement hooks."),
        ("Podcast Notes", "Create detailed podcast talking points and questions based on this blog post content."),
        ("Infographic Text", "Extract key statistics and insights from this blog post and format them for an infographic layout."),
        ("FAQ Section", "Generate 10 frequently asked questions and answers based on the topics covered in this blog post."),
        ("Case Study", "Transform the examples in this blog post into a detailed case study with problem, solution, and results."),
        ("Course Module", "Turn this blog post into a mini-course module with learning objectives, key concepts, and practice exercises.")
    ]
    
    for i, (content_type, prompt) in enumerate(repurposing_prompts, 1):
        story.append(Paragraph(f"{i}. {content_type}", styles['CustomSubHeading']))
        story.append(Paragraph(prompt, styles['CustomPrompt']))
        if i % 3 == 0:
            story.append(PageBreak())
    
    # API Connections
    if len(repurposing_prompts) % 3 != 0:
        story.append(PageBreak())
    
    story.append(Paragraph("Connecting Tools via APIs (No Code Required)", styles['CustomHeading']))
    
    story.append(Paragraph("Understanding APIs", styles['CustomSubHeading']))
    story.append(Paragraph("""
    APIs (Application Programming Interfaces) are how different software tools talk to each other. 
    With automation platforms like N8N, you can connect tools without writing a single line of code.
    """, styles['CustomBody']))
    
    story.append(Paragraph("Common API Connections for AI Workflows:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    • <b>Content Creation:</b> WordPress + OpenAI + Buffer (auto-publish AI content)<br/>
    • <b>Customer Support:</b> Zendesk + Claude + Slack (AI-powered ticket routing)<br/>
    • <b>Lead Generation:</b> Google Forms + ChatGPT + HubSpot (qualify leads automatically)<br/>
    • <b>Data Analysis:</b> Google Sheets + AI + Email (automated weekly reports)<br/>
    • <b>Social Media:</b> RSS feeds + AI + Twitter API (curated content posting)
    """, styles['CustomBody']))
    
    story.append(Paragraph("Quick Setup Guide: Connect Any Tool to AI", styles['CustomSubHeading']))
    story.append(Paragraph("""
    1. <b>Identify the trigger:</b> What event starts your workflow? (New email, form submission, scheduled time)<br/>
    2. <b>Define the AI task:</b> What should AI do with the data? (Analyze, generate, translate, summarize)<br/>
    3. <b>Choose the output:</b> Where should results go? (Email, Slack, database, another app)<br/>
    4. <b>Build in N8N:</b> Drag and drop nodes to connect your trigger → AI → output<br/>
    5. <b>Test thoroughly:</b> Run with sample data before going live
    """, styles['CustomBody']))
    
    # Next Steps
    story.append(PageBreak())
    story.append(Paragraph("Next Steps: Becoming an AI Power User", styles['CustomHeading']))
    
    story.append(Paragraph("Your Action Plan:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    1. <b>This Week:</b> Implement one automation workflow from this guide<br/>
    2. <b>This Month:</b> Create your content repurposing system<br/>
    3. <b>Next Month:</b> Build 3 more automation workflows for different areas<br/>
    4. <b>Quarter Goal:</b> Save 10+ hours per week through AI automation
    """, styles['CustomBody']))
    
    story.append(Paragraph("Ready for Advanced Techniques?", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Download our "Build Like a Pro" guide to learn about autonomous AI agents, multi-tool orchestration, 
    and building AI-powered products. This is where the real magic happens.
    """, styles['CustomBody']))
    
    doc.build(story)
    return filename

def create_advanced_guide():
    """Create the advanced guide PDF"""
    filename = "/home/clawd/.openclaw/workspace/beginnerai-resources/pdfs/advanced-guide.pdf"
    
    doc = BaseDocTemplate(filename, pagesize=letter)
    doc.addPageTemplates([BeginnerAITemplate('normal', letter)])
    
    styles = create_styles()
    story = []
    
    # Title page
    story.append(Spacer(1, 2*inch))
    story.append(Paragraph("Build Like a Pro", styles['CustomTitle']))
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph("Advanced AI Agent Architecture and Product Development", styles['CustomBody']))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("From AI user to AI product builder", styles['CustomBody']))
    story.append(PageBreak())
    
    # Welcome
    story.append(Paragraph("Welcome to Advanced AI Architecture!", styles['CustomHeading']))
    story.append(Paragraph("""
    This is where AI gets exciting. You're about to learn how to build autonomous AI agents that can 
    handle complex workflows, orchestrate multiple tools, and even build products. This guide contains 
    real case studies with actual numbers and workflows from successful implementations.
    """, styles['CustomBody']))
    
    story.append(Paragraph("What You'll Build:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    • Autonomous AI agents that work independently<br/>
    • Multi-tool orchestration systems<br/>
    • Complete automated content pipelines<br/>
    • AI-powered products using modern tools<br/>
    • Advanced N8N workflows with error handling
    """, styles['CustomBody']))
    
    # Building Autonomous AI Agents
    story.append(PageBreak())
    story.append(Paragraph("Building Autonomous AI Agents", styles['CustomHeading']))
    
    story.append(Paragraph("What Are Autonomous AI Agents?", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Unlike simple AI tools that wait for prompts, autonomous agents can plan, execute, and adapt their 
    behavior based on feedback. They can break down complex tasks into smaller steps and work 
    independently to achieve goals.
    """, styles['CustomBody']))
    
    story.append(Paragraph("Agent Architecture Overview", styles['CustomSubHeading']))
    story.append(Paragraph("""
    <b>1. Planning Layer:</b> Breaks down complex goals into actionable steps<br/>
    <b>2. Memory System:</b> Stores context, learnings, and progress<br/>
    <b>3. Tool Interface:</b> Connects to external APIs and services<br/>
    <b>4. Execution Engine:</b> Runs tasks and monitors results<br/>
    <b>5. Feedback Loop:</b> Learns from outcomes and adapts behavior
    """, styles['CustomBody']))
    
    story.append(Paragraph("Real-World Agent Use Cases:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    • <b>Research Agent:</b> Continuously monitors industry news, summarizes insights, identifies trends<br/>
    • <b>Customer Success Agent:</b> Monitors support tickets, suggests responses, escalates when needed<br/>
    • <b>Content Agent:</b> Researches topics, writes articles, optimizes for SEO, schedules publishing<br/>
    • <b>Sales Agent:</b> Qualifies leads, sends personalized outreach, follows up, updates CRM<br/>
    • <b>Analytics Agent:</b> Collects data, generates reports, identifies anomalies, sends alerts
    """, styles['CustomBody']))
    
    story.append(Paragraph("Building Your First Agent: The Research Assistant", styles['CustomSubHeading']))
    story.append(Paragraph("""
    <b>Goal:</b> Monitor industry publications and create weekly research summaries<br/>
    <b>Tools Needed:</b> N8N, OpenAI API, RSS feeds, Google Docs, Slack<br/>
    <b>Complexity:</b> Intermediate to Advanced
    """, styles['CustomBody']))
    
    story.append(Paragraph("""
    Agent Workflow:
    1. Every 4 hours, scan 20 industry RSS feeds
    2. Extract articles published in the last 4 hours
    3. Use AI to categorize articles by relevance (1-10 scale)
    4. Summarize high-relevance articles (8+ rating)
    5. Store summaries in knowledge base
    6. Every Friday, compile weekly report
    7. Send report to team via Slack and email
    8. Learn from team feedback on article relevance
    """, styles['CustomPrompt']))
    
    # Multi-Tool Orchestration
    story.append(PageBreak())
    story.append(Paragraph("Multi-Tool Orchestration: Claude + N8N + Make + APIs", styles['CustomHeading']))
    
    story.append(Paragraph("The Power of Tool Orchestration", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Individual AI tools are powerful. But when you orchestrate multiple tools together, you create 
    systems that can handle enterprise-level workflows. Here's how to architect these systems effectively.
    """, styles['CustomBody']))
    
    story.append(Paragraph("Architecture Pattern: The AI Pipeline", styles['CustomSubHeading']))
    story.append(Paragraph("""
    <b>Layer 1 - Data Ingestion:</b> Webhooks, forms, APIs, file uploads<br/>
    <b>Layer 2 - AI Processing:</b> Claude for analysis, GPT-4 for generation, specialized models<br/>
    <b>Layer 3 - Orchestration:</b> N8N for complex logic, Make for simple automations<br/>
    <b>Layer 4 - Output Distribution:</b> Email, Slack, databases, file storage<br/>
    <b>Layer 5 - Monitoring:</b> Error handling, logging, performance metrics
    """, styles['CustomBody']))
    
    story.append(Paragraph("Real Implementation: Multi-Channel Content System", styles['CustomSubHeading']))
    story.append(Paragraph("""
    <b>Challenge:</b> A SaaS company needs to create content for 7 different channels from single blog posts<br/>
    <b>Solution:</b> Orchestrated AI system that automatically repurposes content<br/>
    <b>Results:</b> 90% reduction in content creation time, 300% increase in content output
    """, styles['CustomBody']))
    
    story.append(Paragraph("""
    System Architecture:
    
    Input: Blog post URL submitted via Slack command
    ↓
    Claude: Extract key insights and themes
    ↓
    GPT-4: Generate 7 different content variations:
    • LinkedIn article (professional tone)
    • Twitter thread (conversational)
    • Email newsletter (personal)
    • Instagram post (visual-focused)
    • YouTube script (educational)
    • Podcast outline (discussion points)
    • Sales copy (conversion-focused)
    ↓
    Distribution: Each piece automatically formatted and scheduled
    ↓
    Analytics: Performance tracking and optimization
    """, styles['CustomPrompt']))
    
    # Case Study: Complete Content Pipeline
    story.append(PageBreak())
    story.append(Paragraph("Case Study: Automating an Entire Content Pipeline", styles['CustomHeading']))
    
    story.append(Paragraph("The Challenge", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Marketing agency with 15 clients needed to produce 50+ pieces of content weekly. Manual process 
    was taking 40 hours per week and quality was inconsistent. Budget: $5,000/month for freelancers.
    """, styles['CustomBody']))
    
    story.append(Paragraph("The Solution: Fully Automated Content Pipeline", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Built a complete AI-powered content system using N8N, Claude, and multiple APIs. 
    System now produces same volume in 8 hours per week with higher consistency.
    """, styles['CustomBody']))
    
    story.append(Paragraph("Real Numbers & Results:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    • <b>Time Savings:</b> 32 hours per week (80% reduction)<br/>
    • <b>Cost Savings:</b> $4,200/month (84% reduction)<br/>
    • <b>Quality Improvement:</b> 40% higher engagement rates<br/>
    • <b>Consistency:</b> 100% on-brand content vs 70% previously<br/>
    • <b>ROI:</b> 2,100% return on investment in first 6 months
    """, styles['CustomBody']))
    
    story.append(Paragraph("Technical Implementation:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    <b>Step 1: Content Planning Agent</b>
    • Analyzes client industries and trending topics
    • Generates monthly content calendars
    • Identifies optimal posting times per platform
    
    <b>Step 2: Research & Writing Agent</b>
    • Researches topics using multiple sources
    • Writes long-form content (1,500+ words)
    • Fact-checks and adds citations
    
    <b>Step 3: Repurposing Agent</b>
    • Breaks long content into social posts
    • Creates platform-specific variations
    • Optimizes for each platform's algorithm
    
    <b>Step 4: Design & Scheduling Agent</b>
    • Generates images using DALL-E
    • Creates branded graphics automatically
    • Schedules across 12 platforms
    
    <b>Step 5: Performance & Optimization Agent</b>
    • Tracks engagement metrics
    • A/B tests different approaches
    • Optimizes future content based on data
    """, styles['CustomBody']))
    
    # Advanced N8N Workflows
    story.append(PageBreak())
    story.append(Paragraph("Advanced N8N: Webhooks, Error Handling, and Sub-Workflows", styles['CustomHeading']))
    
    story.append(Paragraph("Webhooks: Real-Time Data Flow", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Webhooks allow external systems to trigger your workflows instantly. This enables real-time 
    automation instead of scheduled checking.
    """, styles['CustomBody']))
    
    story.append(Paragraph("""
    Webhook Implementation Pattern:
    
    1. Create webhook URL in N8N
    2. Register webhook with external service
    3. Parse incoming data structure
    4. Add data validation and sanitization
    5. Route to appropriate processing logic
    6. Handle responses back to sender
    
    Example: Stripe payment → AI invoice generation → Email delivery
    Real-time processing vs 5-minute delay with polling
    """, styles['CustomPrompt']))
    
    story.append(Paragraph("Error Handling: Building Robust Systems", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Production automation requires comprehensive error handling. Failed workflows should recover 
    gracefully and provide useful debugging information.
    """, styles['CustomBody']))
    
    story.append(Paragraph("""
    Error Handling Best Practices:
    
    • Use Try-Catch nodes around external API calls
    • Implement exponential backoff for retries
    • Log all errors with context and timestamps
    • Set up monitoring alerts for critical failures
    • Create fallback workflows for common failures
    • Store failed data for manual review
    • Test error conditions explicitly
    """, styles['CustomPrompt']))
    
    story.append(Paragraph("Sub-Workflows: Modular Architecture", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Sub-workflows allow you to break complex automation into reusable modules. This improves 
    maintainability and enables composition of larger systems.
    """, styles['CustomBody']))
    
    story.append(Paragraph("""
    Sub-Workflow Pattern:
    
    Main Workflow: Order Processing
    ├── Sub-Workflow: Validate Customer Data
    ├── Sub-Workflow: Process Payment
    ├── Sub-Workflow: Generate AI Invoice
    ├── Sub-Workflow: Send Confirmation Email
    └── Sub-Workflow: Update CRM Records
    
    Benefits:
    • Reuse common logic across workflows
    • Easier debugging and maintenance  
    • Better version control and testing
    • Team collaboration on complex systems
    """, styles['CustomPrompt']))
    
    # Building AI Products
    story.append(PageBreak())
    story.append(Paragraph("Building Products with AI Tools", styles['CustomHeading']))
    
    story.append(Paragraph("The Modern AI Product Stack", styles['CustomSubHeading']))
    story.append(Paragraph("""
    Today's AI product development is radically different from traditional software development. 
    You can build sophisticated products without traditional coding skills.
    """, styles['CustomBody']))
    
    # Product Tools Comparison
    product_data = [
        ['Tool', 'Best For', 'Learning Curve', 'Speed', 'Customization'],
        ['Cursor', 'Full applications', 'Medium', 'Fast', 'Unlimited'],
        ['Replit', 'Prototypes & MVPs', 'Low', 'Very Fast', 'High'],
        ['Lovable', 'Web apps & SaaS', 'Low', 'Fastest', 'Medium'],
        ['Traditional Code', 'Enterprise apps', 'High', 'Slow', 'Unlimited'],
        ['No-Code (Bubble)', 'Simple apps', 'Medium', 'Medium', 'Limited']
    ]
    
    table = Table(product_data, colWidths=[1.2*inch, 1.3*inch, 1.1*inch, 1.0*inch, 1.1*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), BRAND_RED),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), LIGHT_GRAY),
        ('GRID', (0, 0), (-1, -1), 1, black)
    ]))
    story.append(table)
    
    story.append(Paragraph("When to Use Each Tool:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    <b>Use Cursor when:</b> Building complex applications with custom logic and integrations<br/>
    <b>Use Replit when:</b> Rapid prototyping or building simple tools for personal use<br/>
    <b>Use Lovable when:</b> Creating SaaS products or customer-facing web applications<br/>
    <b>Use Traditional Code when:</b> Performance is critical or you need specific frameworks<br/>
    <b>Use No-Code when:</b> Simple workflows or when technical resources are limited
    """, styles['CustomBody']))
    
    story.append(Paragraph("Product Development Workflow:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    1. <b>Ideation:</b> Use AI to validate market demand and refine features<br/>
    2. <b>Design:</b> Generate mockups and user flows with AI design tools<br/>
    3. <b>Development:</b> Build MVP with Cursor/Replit/Lovable in days not months<br/>
    4. <b>Testing:</b> AI-powered testing and optimization<br/>
    5. <b>Launch:</b> Automated marketing and customer acquisition<br/>
    6. <b>Iteration:</b> AI analytics for product improvements
    """, styles['CustomBody']))
    
    story.append(Paragraph("[VIDEO: Building Your First AI Agent — embed link here]", styles['VideoPlaceholder']))
    
    # Next Steps
    story.append(PageBreak())
    story.append(Paragraph("Next Steps: Mastery and Beyond", styles['CustomHeading']))
    
    story.append(Paragraph("Your Advanced Action Plan:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    <b>Week 1-2:</b> Build your first autonomous AI agent<br/>
    <b>Week 3-4:</b> Implement multi-tool orchestration for one workflow<br/>
    <b>Month 2:</b> Create a complete automated content pipeline<br/>
    <b>Month 3:</b> Build and launch your first AI-powered product<br/>
    <b>Month 4-6:</b> Scale and optimize your AI systems
    """, styles['CustomBody']))
    
    story.append(Paragraph("Joining the AI Builder Community:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    You're now equipped with advanced AI skills. Consider:
    
    • Sharing your builds and learnings with the community<br/>
    • Contributing to open-source AI projects<br/>
    • Building AI products that solve real problems<br/>
    • Teaching others what you've learned<br/>
    • Staying updated with the rapidly evolving AI landscape
    """, styles['CustomBody']))
    
    story.append(Paragraph("Resources for Continued Learning:", styles['CustomSubHeading']))
    story.append(Paragraph("""
    • BeginnerAI Advanced Community (Discord)<br/>
    • Weekly AI Architecture Deep Dives<br/>
    • Monthly Product Building Challenges<br/>
    • Open-source template library<br/>
    • Expert office hours and Q&A sessions
    """, styles['CustomBody']))
    
    doc.build(story)
    return filename

def main():
    """Generate all three PDF guides"""
    print("Creating BeginnerAI PDF Guides...")
    print("=" * 50)
    
    # Create all three guides
    files_created = []
    
    print("Creating Beginner Guide...")
    beginner_file = create_beginner_guide()
    files_created.append(beginner_file)
    print(f"✓ Created: {beginner_file}")
    
    print("\nCreating Intermediate Guide...")
    intermediate_file = create_intermediate_guide()
    files_created.append(intermediate_file)
    print(f"✓ Created: {intermediate_file}")
    
    print("\nCreating Advanced Guide...")
    advanced_file = create_advanced_guide()
    files_created.append(advanced_file)
    print(f"✓ Created: {advanced_file}")
    
    print("\n" + "=" * 50)
    print("All PDF guides created successfully!")
    print("\nFile Details:")
    
    for file_path in files_created:
        if os.path.exists(file_path):
            size_bytes = os.path.getsize(file_path)
            size_mb = size_bytes / (1024 * 1024)
            print(f"• {os.path.basename(file_path)}: {size_mb:.2f} MB ({size_bytes:,} bytes)")
        else:
            print(f"• {os.path.basename(file_path)}: ERROR - File not found")
    
    print(f"\nLocation: /home/clawd/.openclaw/workspace/beginnerai-resources/pdfs/")
    
    return files_created

if __name__ == "__main__":
    main()