from django.shortcuts import render
from .models import PersonalInfo, Education, SkillCategory, Project, Language


def index(request):
    personal = PersonalInfo.objects.first()
    educations = Education.objects.all()
    skill_categories = SkillCategory.objects.prefetch_related('skills').all()
    projects = Project.objects.all()
    languages = Language.objects.all()

    context = {
        'personal': personal,
        'educations': educations,
        'skill_categories': skill_categories,
        'projects': projects,
        'languages': languages,
    }
    return render(request, 'resume_app/index.html', context)
