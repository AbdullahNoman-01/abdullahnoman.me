import os
import sys
import django
from pathlib import Path

base_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(base_dir))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from portfolio.models import Profile
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

# 1. Update Profile in DB
profile = Profile.objects.first()
if profile:
    profile.name = "Md. Abdul Al Noman"
    profile.title = "Python Developer | Django | React | API Architecture"
    profile.phone = "+8801627729603"
    profile.email = "abdullahalnoman4343n@gmail.com"
    profile.location = "Chuadanga District, Bangladesh"
    profile.linkedin_url = "https://linkedin.com/in/abdullahnoman1/"
    profile.github_url = "https://github.com/AbdullahNoman-01"
    profile.save()
    print("Profile updated successfully in DB:", profile.name)

# 2. Generate Professional ATS-compliant PDF
base_dir = Path(__file__).resolve().parent.parent
static_media = base_dir / 'static' / 'media'
static_media.mkdir(parents=True, exist_ok=True)
pdf_paths = [
    static_media / 'Abdullah_Noman_Resume.pdf',
    static_media / 'resume.pdf'
]

def build_pdf(filename):
    doc = SimpleDocTemplate(
        str(filename),
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=32,
        bottomMargin=32
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=22,
        textColor=colors.HexColor('#111827'),
        alignment=TA_LEFT,
        spaceAfter=3
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=colors.HexColor('#1f2937'),
        alignment=TA_LEFT,
        spaceAfter=6
    )

    contact_style = ParagraphStyle(
        'DocContact',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#374151'),
        alignment=TA_LEFT,
        spaceAfter=8
    )

    heading_style = ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=colors.HexColor('#111827'),
        spaceBefore=7,
        spaceAfter=4,
        textTransform='uppercase'
    )

    body_style = ParagraphStyle(
        'BodyText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12.5,
        textColor=colors.HexColor('#374151'),
        alignment=TA_LEFT,
        spaceAfter=4
    )

    project_title_style = ParagraphStyle(
        'ProjectTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13,
        textColor=colors.HexColor('#111827'),
        spaceBefore=4,
        spaceAfter=1
    )

    meta_style = ParagraphStyle(
        'ProjectMeta',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#4b5563'),
        spaceAfter=2
    )

    bullet_style = ParagraphStyle(
        'BulletPoint',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#374151'),
        leftIndent=12,
        firstLineIndent=-10,
        spaceAfter=2
    )

    story = []

    # Header
    story.append(Paragraph("Md. Abdul Al Noman", title_style))
    story.append(Paragraph("Python Developer | Django | React | API Architecture", subtitle_style))
    
    contact_text = (
        "+8801627729603 &nbsp;&nbsp;/&nbsp;&nbsp; "
        '<a href="mailto:abdullahalnoman4343n@gmail.com" color="#2563eb"><u>abdullahalnoman4343n@gmail.com</u></a> &nbsp;&nbsp;/&nbsp;&nbsp; '
        "Chuadanga District, Bangladesh &nbsp;&nbsp;/&nbsp;&nbsp; "
        '<a href="https://linkedin.com/in/abdullahnoman1/" color="#2563eb"><u>linkedin.com/in/abdullahnoman1/</u></a>'
    )
    story.append(Paragraph(contact_text, contact_style))

    # Divider
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#374151'), spaceBefore=2, spaceAfter=6))

    # Summary
    story.append(Paragraph("SUMMARY", heading_style))
    summary_text = (
        "An aspiring Full-Stack Developer with hands-on experience building web applications using Python, "
        "Django, and Django REST Framework. Specialize in developing secure REST APIs, managing relational databases, "
        "and implementing authentication and business logic. Experienced in deploying web applications and integrating "
        "frontend technologies. Passionate about writing clean, maintainable code and building scalable solutions to "
        "real-world problems."
    )
    story.append(Paragraph(summary_text, body_style))

    # Divider
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#374151'), spaceBefore=4, spaceAfter=6))

    # Project and Practical Experience
    story.append(Paragraph("PROJECT AND PRACTICAL EXPERIENCE", heading_style))

    # Project 1
    story.append(Paragraph("Property Rental & Management System", project_title_style))
    story.append(Paragraph('<b>GitHub</b>- <a href="https://github.com/AbdullahNoman-01/Property-Rental-Management-System" color="#2563eb"><u>https://github.com/AbdullahNoman-01/Property-Rental-Management-System</u></a>', bullet_style))
    story.append(Paragraph("Personal Project | Django, Python, PostgreSQL, HTML, CSS, Bootstrap", meta_style))
    story.append(Paragraph("• Developed a property rental platform with owner and tenant roles.", bullet_style))
    story.append(Paragraph("• Implemented authentication, property CRUD, search, and filtering.", bullet_style))
    story.append(Paragraph("• Built rental request management, notifications, and review features.", bullet_style))
    story.append(Paragraph("• Applied role-based permissions and Django ORM query optimization.", bullet_style))
    story.append(Spacer(1, 4))

    # Project 2
    story.append(Paragraph("Restaurant Website", project_title_style))
    story.append(Paragraph('<b>Live Demo</b>: <a href="https://restaurant-website-28vd.onrender.com/" color="#2563eb"><u>https://restaurant-website-28vd.onrender.com/</u></a>', bullet_style))
    story.append(Paragraph("Personal Project | Django, Python, SQLite, HTML, CSS, Bootstrap", meta_style))
    story.append(Paragraph("• Designed a restaurant website with a modern and user-friendly interface.", bullet_style))
    story.append(Paragraph("• Architected food menu browsing, cart management, and an integrated checkout process.", bullet_style))
    story.append(Paragraph("• Optimized food menu browsing, cart management, and an integrated checkout process.", bullet_style))
    story.append(Paragraph("• Designed intuitive navigation and deployed the website on Render.", bullet_style))
    story.append(Spacer(1, 4))

    # Project 3
    story.append(Paragraph("Bank Account Management API", project_title_style))
    story.append(Paragraph('<b>Live Demo</b>: <a href="https://mini-bank-management-system-api.onrender.com/" color="#2563eb"><u>https://mini-bank-management-system-api.onrender.com/</u></a>', bullet_style))
    story.append(Paragraph("Personal Project | Django REST Framework, Python, SQLite", meta_style))
    story.append(Paragraph("• Engineered REST APIs for bank account creation and account management.", bullet_style))
    story.append(Paragraph("• Implemented deposit, withdrawal, and money transfer functionality.", bullet_style))
    story.append(Paragraph("• Added authentication, input validation, and transaction history.", bullet_style))
    story.append(Paragraph("• Applied database transaction handling to maintain data consistency.", bullet_style))

    # Divider
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#374151'), spaceBefore=6, spaceAfter=6))

    # Education
    story.append(Paragraph("EDUCATION", heading_style))
    story.append(Paragraph("<b>B.Sc. in Computer Science & Engineering</b>", project_title_style))
    story.append(Paragraph("<b>Jamalpur Science and Technology University</b>, Jamalpur", meta_style))
    story.append(Spacer(1, 3))
    story.append(Paragraph("<b>Higher Secondary Certificate (HSC)</b>", project_title_style))
    story.append(Paragraph("<b>Mohammadpur Government College</b>, Mohammadpur, Dhaka", meta_style))

    # Divider
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#374151'), spaceBefore=6, spaceAfter=6))

    # Relevant Skills
    story.append(Paragraph("RELEVANT SKILLS", heading_style))
    skills_text = (
        "<b>Full Stack</b> &nbsp;/&nbsp; <b>Python Django</b> &nbsp;/&nbsp; <b>Django Rest Framework</b> &nbsp;/&nbsp; "
        "<b>React JS</b> &nbsp;/&nbsp; <b>Tailwind CSS</b> &nbsp;/&nbsp; <b>Bootstrap</b> &nbsp;/&nbsp; "
        "<b>PostgreSQL</b> &nbsp;/&nbsp; <b>SQLite</b> &nbsp;/&nbsp; <b>JWT Authentication</b> &nbsp;/&nbsp; "
        "<b>Permissions</b> &nbsp;/&nbsp; <b>OOP</b> &nbsp;/&nbsp; <b>DSA</b> &nbsp;/&nbsp; <b>GitHub</b> &nbsp;/&nbsp; <b>Postman</b>"
    )
    story.append(Paragraph(skills_text, body_style))

    doc.build(story)
    print("Generated PDF at:", filename)

for p in pdf_paths:
    build_pdf(p)
