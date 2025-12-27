from django.db import models
from django.utils import timezone
from django.core.validators import MinLengthValidator

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        abstract = True

class Service(BaseModel):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=100, help_text="Font Awesome icon class")
    order = models.IntegerField(default=0)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['order']

class Project(BaseModel):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/')
    technologies = models.CharField(max_length=300)
    completion_date = models.DateField()
    client_name = models.CharField(max_length=200)
    live_url = models.URLField(blank=True, null=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-completion_date']

class BlogPost(BaseModel):
    title = models.CharField(max_length=300)
    slug = models.SlugField(unique=True)
    content = models.TextField()
    excerpt = models.TextField(max_length=500)
    author = models.CharField(max_length=100)
    featured_image = models.ImageField(upload_to='blog/')
    published_date = models.DateTimeField(default=timezone.now)
    views = models.IntegerField(default=0)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-published_date']

class News(BaseModel):
    title = models.CharField(max_length=300)
    content = models.TextField()
    date = models.DateField()
    source = models.CharField(max_length=200, blank=True)
    link = models.URLField(blank=True, null=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name_plural = 'News'
        ordering = ['-date']

class Testimonial(BaseModel):
    client_name = models.CharField(max_length=200)
    client_position = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    content = models.TextField(validators=[MinLengthValidator(10)])
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    avatar = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.client_name} - {self.company}"
    
    class Meta:
        ordering = ['-created_at']

class FAQ(BaseModel):
    question = models.CharField(max_length=500)
    answer = models.TextField()
    category = models.CharField(max_length=100)
    order = models.IntegerField(default=0)
    
    def __str__(self):
        return self.question[:100]
    
    class Meta:
        ordering = ['category', 'order']

class ContactMessage(BaseModel):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    company = models.CharField(max_length=200, blank=True, null=True)
    subject_type = models.CharField(
        max_length=50,
        choices=[
            ('general', 'General Inquiry'),
            ('sales', 'Sales & Pricing'),
            ('support', 'Technical Support'),
            ('partnership', 'Partnership Opportunity'),
            ('careers', 'Careers & Employment'),
            ('feedback', 'Feedback & Suggestions'),
            ('other', 'Other'),
        ],
        default='general'
    )
    priority = models.CharField(
        max_length=20,
        choices=[
            ('normal', 'Normal'),
            ('urgent', 'Urgent'),
            ('high', 'High'),
            ('low', 'Low'),
        ],
        default='normal'
    )
    subject = models.CharField(max_length=300)
    message = models.TextField()
    service_interest = models.JSONField(blank=True, null=True)  # Store array of selected services
    newsletter_subscription = models.BooleanField(default=False)
    marketing_consent = models.BooleanField(default=False)
    is_read = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name}: {self.subject}"
    
    class Meta:
        ordering = ['-created_at']

# In fush/models.py, make sure you have:
class Policy(BaseModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    content = models.TextField()
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title        
