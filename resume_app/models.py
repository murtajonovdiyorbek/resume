from django.db import models


class PersonalInfo(models.Model):
    name = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=50)
    location = models.CharField(max_length=300)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    about = models.TextField()

    def __str__(self):
        return self.name


class Education(models.Model):
    institution = models.CharField(max_length=200)
    field = models.CharField(max_length=200)
    degree = models.CharField(max_length=100)
    location = models.CharField(max_length=200, blank=True)
    start_year = models.CharField(max_length=10)
    end_year = models.CharField(max_length=10, default='Present')
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.institution} - {self.field}"


class SkillCategory(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = 'Skill Categories'

    def __str__(self):
        return self.name


class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100)
    level = models.IntegerField(default=80, help_text="Percentage 0-100")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class Project(models.Model):
    TYPE_CHOICES = [
        ('bot', 'Telegram Bot'),
        ('web', 'Web Application'),
        ('api', 'API'),
        ('other', 'Other'),
    ]
    name = models.CharField(max_length=200)
    description = models.TextField()
    project_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='web')
    technologies = models.CharField(max_length=300)
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name

    def get_tech_list(self):
        return [t.strip() for t in self.technologies.split(',')]


class Language(models.Model):
    name = models.CharField(max_length=100)
    level = models.CharField(max_length=100)
    percentage = models.IntegerField(default=100)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name
