from django.contrib import admin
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

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'is_open_to_work', 'resume_file', 'updated_at')
    fieldsets = (
        ("Personal Information", {
            "fields": ("name", "title", "status_pill", "tagline", "bio", "avatar", "is_open_to_work")
        }),
        ("Resume Upload (PDF / Document)", {
            "fields": ("resume_file",),
            "description": "Upload your resume file here. It will automatically be made downloadable and previewable on your portfolio!"
        }),
        ("Contact & Social Links", {
            "fields": ("email", "phone", "location", "github_url", "linkedin_url", "whatsapp_number", "facebook_url", "blog_url")
        }),
    )

class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1

@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    inlines = [SkillInline]

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'proficiency', 'order')
    list_filter = ('category',)
    list_editable = ('proficiency', 'order')

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_featured', 'order', 'created_at')
    list_filter = ('category', 'is_featured')
    search_fields = ('title', 'technologies', 'description')
    list_editable = ('is_featured', 'order')

@admin.register(MLModelShowcase)
class MLModelShowcaseAdmin(admin.ModelAdmin):
    list_display = ('title', 'algorithm', 'metric_label', 'metric_value', 'order')
    list_editable = ('order',)

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('degree', 'institution', 'start_year', 'end_year', 'order')
    list_editable = ('order',)

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'issuer', 'issue_date', 'order')
    list_editable = ('order',)

@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'organization', 'date', 'order')
    list_editable = ('order',)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')
