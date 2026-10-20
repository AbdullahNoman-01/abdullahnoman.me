from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=150, default="Abdullah Noman")
    title = models.CharField(max_length=200, default="Computer Science & Engineering Student")
    tagline = models.CharField(
        max_length=250, 
        default="Exploring Web Development, Machine Learning & Software Engineering"
    )
    status_pill = models.CharField(
        max_length=150, 
        default="Python & Django Developer • React Learner • Building Real-World Projects"
    )
    bio = models.TextField(
        default="I’m a passionate Full-Stack Web Developer specializing in Python, Django, Django REST Framework, and React.I enjoy building secure, scalable, and responsive web applications using modern technologies.Currently exploring Software Engineering, REST APIs, database management, and innovative web development solutions."
    )
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    resume_file = models.FileField(
        upload_to='resumes/', 
        blank=True, 
        null=True, 
        help_text="Upload your PDF or Word resume here"
    )
    is_open_to_work = models.BooleanField(default=True)
    email = models.EmailField(default="contact@abdullahnoman.me")
    phone = models.CharField(max_length=50, blank=True, default="+880 1700-000000")
    location = models.CharField(max_length=100, default="Dhaka, Bangladesh")
    github_url = models.URLField(blank=True, default="https://github.com/")
    linkedin_url = models.URLField(blank=True, default="https://linkedin.com/")
    whatsapp_number = models.CharField(max_length=50, blank=True, default="+8801700000000")
    facebook_url = models.URLField(blank=True, default="https://facebook.com/")
    blog_url = models.URLField(blank=True, default="#")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile - {self.name}"

    class Meta:
        verbose_name = "Profile & Resume"
        verbose_name_plural = "Profiles & Resumes"


class SkillCategory(models.Model):
    name = models.CharField(max_length=100)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = "Skill Categories"

    def __str__(self):
        return self.name


class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(default=85, help_text="Percentage 1-100")
    icon = models.CharField(max_length=60, default="fa-code", help_text="FontAwesome or devicon class")
    badge_color = models.CharField(max_length=30, default="cyan")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return f"{self.name} ({self.proficiency}%)"


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('all', 'All'),
        ('fullstack', 'Full Stack'),
        ('ml', 'Machine Learning'),
        ('frontend', 'Frontend'),
        ('backend', 'Backend & API'),
    ]
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='fullstack')
    short_description = models.CharField(max_length=280)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    technologies = models.CharField(
        max_length=255, 
        help_text="Comma-separated: Python, Django, React, Scikit-learn, etc."
    )
    live_demo_url = models.URLField(blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    is_featured = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.technologies.split(',') if t.strip()]


class MLModelShowcase(models.Model):
    title = models.CharField(max_length=200)
    algorithm = models.CharField(max_length=120)
    metric_label = models.CharField(max_length=80, default="Accuracy")
    metric_value = models.CharField(max_length=50, default="96.4%")
    dataset_info = models.CharField(max_length=200, default="Curated Dataset (15,000+ entries)")
    description = models.TextField()
    architecture = models.CharField(max_length=200, blank=True, default="Neural Network / Random Forest")
    github_url = models.URLField(blank=True, null=True)
    live_demo_url = models.URLField(blank=True, null=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = "ML Model Showcase"
        verbose_name_plural = "ML Model Showcases"

    def __str__(self):
        return f"{self.title} - {self.algorithm}"


class Education(models.Model):
    degree = models.CharField(max_length=200)
    institution = models.CharField(max_length=250)
    field_of_study = models.CharField(max_length=200, default="Computer Science & Engineering")
    start_year = models.CharField(max_length=20)
    end_year = models.CharField(max_length=30, default="Present")
    grade = models.CharField(max_length=80, blank=True, default="CGPA: 3.85 / 4.00")
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Certification(models.Model):
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200)
    issue_date = models.CharField(max_length=60)
    credential_id = models.CharField(max_length=120, blank=True)
    credential_url = models.URLField(blank=True, null=True)
    badge_image = models.ImageField(upload_to='certifications/', blank=True, null=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.title} ({self.issuer})"


class Achievement(models.Model):
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    date = models.CharField(max_length=60)
    description = models.TextField()
    icon = models.CharField(max_length=60, default="fa-trophy")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=250)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Message from {self.name} - {self.subject}"
