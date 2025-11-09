"""
Generate PowerPoint Presentation for Mood Journal Project
Install required library: pip install python-pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_mood_journal_presentation():
    # Create presentation object
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Define color scheme
    BLUE = RGBColor(44, 90, 160)
    LIGHT_BLUE = RGBColor(231, 243, 255)
    DARK_BLUE = RGBColor(30, 61, 111)
    WHITE = RGBColor(255, 255, 255)
    GRAY = RGBColor(102, 102, 102)
    
    # Slide 1: Title Slide
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BLUE
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "📔 MOOD JOURNAL"
    title_para = title_frame.paragraphs[0]
    title_para.alignment = PP_ALIGN.CENTER
    title_para.font.size = Pt(60)
    title_para.font.bold = True
    title_para.font.color.rgb = WHITE
    
    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.5), Inches(8), Inches(0.8))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "AI-Powered Sentiment Analysis & Mental Wellness Tracker"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.alignment = PP_ALIGN.CENTER
    subtitle_para.font.size = Pt(24)
    subtitle_para.font.color.rgb = WHITE
    
    # Tagline
    tagline_box = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(0.5))
    tagline_frame = tagline_box.text_frame
    tagline_frame.text = '"Your Personal Mental Health Companion"'
    tagline_para = tagline_frame.paragraphs[0]
    tagline_para.alignment = PP_ALIGN.CENTER
    tagline_para.font.size = Pt(18)
    tagline_para.font.italic = True
    tagline_para.font.color.rgb = LIGHT_BLUE
    
    # Slide 2: Problem Statement
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "🤔 The Problem We're Solving"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = BLUE
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    problems = [
        ("😔 Mental Health Crisis", "1 in 4 people struggle with mental health issues"),
        ("📝 Manual Tracking Limitations", "Traditional journaling lacks analytical insights"),
        ("⏰ Time-Consuming Analysis", "Manually analyzing entries is tedious"),
        ("📊 Lack of Actionable Insights", "People need data-driven recommendations")
    ]
    
    for title_text, desc in problems:
        p = tf.add_paragraph()
        p.text = title_text
        p.font.bold = True
        p.font.size = Pt(20)
        p.font.color.rgb = BLUE
        p.level = 0
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(16)
        p2.font.color.rgb = GRAY
        p2.level = 1
        p2.space_after = Pt(10)
    
    # Slide 3: Solution
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "💡 Our Solution"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = BLUE
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    solutions = [
        ("🤖 AI-Powered Analysis", "Automatic sentiment detection using NLP"),
        ("📈 Visual Analytics", "Beautiful charts and comprehensive reports"),
        ("💙 Personalized Care", "Smart recommendations based on patterns")
    ]
    
    for title_text, desc in solutions:
        p = tf.add_paragraph()
        p.text = title_text
        p.font.bold = True
        p.font.size = Pt(22)
        p.font.color.rgb = BLUE
        p.level = 0
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(18)
        p2.font.color.rgb = GRAY
        p2.level = 1
        p2.space_after = Pt(15)
    
    # Slide 4: Key Features
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "✨ Key Features"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = BLUE
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    features = [
        "✏️ Smart Journaling - Intuitive writing interface",
        "🎯 Sentiment Analysis - VADER & TextBlob hybrid",
        "📊 Analytics Dashboard - Visual reports and trends",
        "🔍 Smart Search - Filter by date and mood",
        "📤 Export Data - Export to Excel",
        "🔐 Secure & Private - User authentication"
    ]
    
    for feature in features:
        p = tf.add_paragraph()
        p.text = feature
        p.font.size = Pt(20)
        p.font.color.rgb = GRAY
        p.level = 0
        p.space_after = Pt(8)
    
    # Slide 5: Technology Stack
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "🛠️ Technology Stack"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = BLUE
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    tech_sections = [
        ("🖥️ Frontend", ["Tkinter - Desktop GUI", "ttk - Professional widgets", "Custom styling"]),
        ("🧠 AI/ML & NLP", ["VADER - Sentiment analyzer", "TextBlob - NLP", "Hybrid Model"]),
        ("💾 Data Management", ["SQLite - Database", "Pandas - Data manipulation", "Openpyxl - Excel export"]),
        ("📊 Visualization", ["Matplotlib - Charts", "Professional graphs", "Custom reports"])
    ]
    
    for section_title, items in tech_sections:
        p = tf.add_paragraph()
        p.text = section_title
        p.font.bold = True
        p.font.size = Pt(20)
        p.font.color.rgb = BLUE
        p.level = 0
        
        for item in items:
            p2 = tf.add_paragraph()
            p2.text = item
            p2.font.size = Pt(16)
            p2.font.color.rgb = GRAY
            p2.level = 1
        
        tf.add_paragraph()
    
    # Slide 6: System Architecture
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "🏗️ System Architecture"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = BLUE
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    arch_text = """User Login Interface
    ↓
Main Dashboard (3 Tabs)
    ↓
Write Entry | View List | Analytics
    ↓
AI Sentiment Analyzer (VADER + TextBlob)
    ↓
SQLite Database (Users & Entries)"""
    
    p = tf.add_paragraph()
    p.text = arch_text
    p.font.size = Pt(18)
    p.font.color.rgb = GRAY
    p.font.name = 'Courier New'
    
    # Slide 7: AI Sentiment Analysis
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "🧠 AI Sentiment Analysis"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = BLUE
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    p = tf.add_paragraph()
    p.text = "Hybrid Analysis Approach"
    p.font.bold = True
    p.font.size = Pt(24)
    p.font.color.rgb = BLUE
    p.space_after = Pt(15)
    
    ai_content = [
        ("1️⃣ VADER", "Social media optimized, handles emojis"),
        ("2️⃣ TextBlob", "Pattern-based, subjectivity detection"),
        ("3️⃣ Hybrid Model", "85%+ accuracy rate")
    ]
    
    for title_text, desc in ai_content:
        p = tf.add_paragraph()
        p.text = title_text
        p.font.bold = True
        p.font.size = Pt(20)
        p.font.color.rgb = BLUE
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(16)
        p2.font.color.rgb = GRAY
        p2.level = 1
        p2.space_after = Pt(10)
    
    p = tf.add_paragraph()
    p.text = "\nMood Classification:"
    p.font.bold = True
    p.font.size = Pt(18)
    p.font.color.rgb = BLUE
    
    moods = [
        "😊 Very Positive (>0.5)",
        "🙂 Positive (0.1 to 0.5)",
        "😐 Neutral (-0.1 to 0.1)",
        "😔 Negative (-0.5 to -0.1)",
        "😢 Very Negative (<-0.5)"
    ]
    
    for mood in moods:
        p = tf.add_paragraph()
        p.text = mood
        p.font.size = Pt(16)
        p.font.color.rgb = GRAY
        p.level = 1
    
    # Slide 8: Core Functionalities
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "⚙️ Core Functionalities"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = BLUE
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    functionalities = [
        ("Write Entries Tab", ["Professional text editor", "Auto-save", "Real-time sentiment detection"]),
        ("Entries List Tab", ["Columnar display", "Date & mood filters", "Excel export"]),
        ("Analytics Tab", ["Time period selection", "Professional reports", "Visual charts"])
    ]
    
    for func_title, items in functionalities:
        p = tf.add_paragraph()
        p.text = func_title
        p.font.bold = True
        p.font.size = Pt(20)
        p.font.color.rgb = BLUE
        
        for item in items:
            p2 = tf.add_paragraph()
            p2.text = item
            p2.font.size = Pt(16)
            p2.font.color.rgb = GRAY
            p2.level = 1
        
        tf.add_paragraph()
    
    # Slide 9: Use Cases
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "💼 Real-World Applications"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = BLUE
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    use_cases = [
        ("👤 Individuals", "Personal mental health tracking and self-reflection"),
        ("🎓 Students", "Academic stress monitoring and study-life balance"),
        ("💼 Professionals", "Work-life balance and burnout prevention"),
        ("🏥 Healthcare", "Patient mood tracking and therapy supplement")
    ]
    
    for case_title, desc in use_cases:
        p = tf.add_paragraph()
        p.text = case_title
        p.font.bold = True
        p.font.size = Pt(20)
        p.font.color.rgb = BLUE
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(16)
        p2.font.color.rgb = GRAY
        p2.level = 1
        p2.space_after = Pt(12)
    
    # Slide 10: Project Statistics
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "📈 Project Metrics"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = BLUE
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    p = tf.add_paragraph()
    p.text = "Technical Achievements:"
    p.font.bold = True
    p.font.size = Pt(22)
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)
    
    stats = [
        "📝 1,500+ lines of Python code",
        "🔧 5 main modules with professional architecture",
        "✅ 30+ functions implementing core features",
        "⚡ <1 second analysis time",
        "📊 Handles 10,000+ entries smoothly",
        "🎯 85%+ sentiment accuracy rate"
    ]
    
    for stat in stats:
        p = tf.add_paragraph()
        p.text = stat
        p.font.size = Pt(18)
        p.font.color.rgb = GRAY
        p.space_after = Pt(8)
    
    # Slide 11: Future Roadmap
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "🚀 Future Enhancements"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = BLUE
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    future_plans = [
        ("Phase 1: Enhanced AI", "Deep learning models, multi-emotion detection"),
        ("Phase 2: Mobile App", "iOS & Android with cloud sync"),
        ("Phase 3: Social Features", "Community support and resources"),
        ("Phase 4: Advanced Analytics", "Predictive analytics and custom reports")
    ]
    
    for phase, desc in future_plans:
        p = tf.add_paragraph()
        p.text = phase
        p.font.bold = True
        p.font.size = Pt(20)
        p.font.color.rgb = BLUE
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(16)
        p2.font.color.rgb = GRAY
        p2.level = 1
        p2.space_after = Pt(12)
    
    # Slide 12: Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "✨ Conclusion"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = BLUE
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    p = tf.add_paragraph()
    p.text = "Key Achievements:"
    p.font.bold = True
    p.font.size = Pt(22)
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)
    
    achievements = [
        "✅ Fully functional desktop application",
        "✅ 85%+ accurate sentiment analysis",
        "✅ Professional-grade UI/UX design",
        "✅ Comprehensive analytics & reporting",
        "✅ Secure & private data handling"
    ]
    
    for achievement in achievements:
        p = tf.add_paragraph()
        p.text = achievement
        p.font.size = Pt(18)
        p.font.color.rgb = GRAY
        p.space_after = Pt(8)
    
    p = tf.add_paragraph()
    p.text = "\nImpact:"
    p.font.bold = True
    p.font.size = Pt(22)
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)
    
    p = tf.add_paragraph()
    p.text = "Empowering users to take control of their mental wellness through data-driven insights and personalized recommendations."
    p.font.size = Pt(16)
    p.font.color.rgb = GRAY
    
    # Slide 13: Thank You
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BLUE
    
    # Thank you text
    thanks_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1))
    thanks_frame = thanks_box.text_frame
    thanks_frame.text = "🙏 Thank You!"
    thanks_para = thanks_frame.paragraphs[0]
    thanks_para.alignment = PP_ALIGN.CENTER
    thanks_para.font.size = Pt(60)
    thanks_para.font.bold = True
    thanks_para.font.color.rgb = WHITE
    
    # Subtitle
    sub_box = slide.shapes.add_textbox(Inches(1), Inches(3.5), Inches(8), Inches(0.5))
    sub_frame = sub_box.text_frame
    sub_frame.text = "Questions & Discussion"
    sub_para = sub_frame.paragraphs[0]
    sub_para.alignment = PP_ALIGN.CENTER
    sub_para.font.size = Pt(24)
    sub_para.font.color.rgb = WHITE
    
    # Contact info
    contact_box = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(1))
    contact_frame = contact_box.text_frame
    contact_frame.text = '"Your mental wellness matters. Track it, understand it, improve it."\n\n💙 Mood Journal - Powered by AI, Designed for You'
    contact_para = contact_frame.paragraphs[0]
    contact_para.alignment = PP_ALIGN.CENTER
    contact_para.font.size = Pt(16)
    contact_para.font.italic = True
    contact_para.font.color.rgb = LIGHT_BLUE
    
    # Save presentation
    prs.save('Mood_Journal_Presentation.pptx')
    print("✅ Presentation created successfully!")
    print("📄 File saved as: Mood_Journal_Presentation.pptx")

if __name__ == "__main__":
    create_mood_journal_presentation()