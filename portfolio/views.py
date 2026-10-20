import os
from django.shortcuts import render
from django.http import JsonResponse, FileResponse, Http404
from django.views.decorators.http import require_POST
from django.conf import settings
from .models import (
    Profile,
    SkillCategory,
    Skill,
    Project,
    MLModelShowcase,
    Education,
    Certification,
    Achievement,
    ContactMessage
)

def home_view(request):
    profile = Profile.objects.first()
    skill_categories = SkillCategory.objects.prefetch_related('skills').all()
    projects = Project.objects.all()
    ml_showcases = MLModelShowcase.objects.all()
    educations = Education.objects.all()
    certifications = Certification.objects.all()
    achievements = Achievement.objects.all()

    context = {
        'profile': profile,
        'skill_categories': skill_categories,
        'projects': projects,
        'ml_showcases': ml_showcases,
        'educations': educations,
        'certifications': certifications,
        'achievements': achievements,
    }
    # Both base.html and home.html are supported
    return render(request, 'base.html', context)


@require_POST
def contact_submit(request):
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    subject = request.POST.get('subject', '').strip()
    message = request.POST.get('message', '').strip()

    if not name or not email or not message:
        return JsonResponse({
            'status': 'error',
            'message': 'Please fill out all required fields (Name, Email, Message).'
        }, status=400)

    # Save to database
    msg = ContactMessage.objects.create(
        name=name,
        email=email,
        subject=subject or 'Portfolio Inquiry',
        message=message
    )

    return JsonResponse({
        'status': 'success',
        'message': f'Thank you {name}! Your message has been received. I will get back to you shortly.'
    })


from django.views.decorators.clickjacking import xframe_options_exempt, xframe_options_sameorigin


def download_resume(request):
    profile = Profile.objects.first()
    file_obj = None
    filename = 'Md_Abdul_Al_Noman_Resume.pdf'

    if profile and profile.resume_file:
        try:
            file_obj = profile.resume_file.open('rb')
            filename = os.path.basename(profile.resume_file.name)
            if not filename.lower().endswith('.pdf'):
                filename = 'Md_Abdul_Al_Noman_Resume.pdf'
        except Exception:
            file_obj = None

    if not file_obj:
        static_resume = settings.BASE_DIR / 'static' / 'media' / 'Abdullah_Noman_Resume.pdf'
        if not os.path.exists(static_resume):
            static_resume = settings.BASE_DIR / 'static' / 'media' / 'resume.pdf'
        if os.path.exists(static_resume):
            file_obj = open(static_resume, 'rb')
            filename = 'Md_Abdul_Al_Noman_Resume.pdf'

    if file_obj:
        response = FileResponse(file_obj, as_attachment=True, filename=filename)
        return response

    raise Http404("Resume file not found.")


@xframe_options_exempt
def view_resume(request):
    profile = Profile.objects.first()
    file_obj = None
    filename = 'Md_Abdul_Al_Noman_Resume.pdf'

    if profile and profile.resume_file:
        try:
            file_obj = profile.resume_file.open('rb')
            filename = os.path.basename(profile.resume_file.name)
        except Exception:
            file_obj = None

    if not file_obj:
        static_resume = settings.BASE_DIR / 'static' / 'media' / 'Abdullah_Noman_Resume.pdf'
        if not os.path.exists(static_resume):
            static_resume = settings.BASE_DIR / 'static' / 'media' / 'resume.pdf'
        if os.path.exists(static_resume):
            file_obj = open(static_resume, 'rb')
            filename = 'Md_Abdul_Al_Noman_Resume.pdf'

    if file_obj:
        response = FileResponse(file_obj, content_type='application/pdf')
        response['Content-Disposition'] = f'inline; filename="{filename}"'
        response['X-Frame-Options'] = 'SAMEORIGIN'
        return response

    raise Http404("Resume file not found.")


