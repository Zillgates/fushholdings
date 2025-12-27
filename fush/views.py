from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.core.mail import send_mail
from django.contrib import messages
from django.conf import settings
from django.views.generic import ListView, DetailView, TemplateView
from .models import (
    Service, Project, BlogPost, News, 
    Testimonial, FAQ, ContactMessage, Policy
)

class HomeView(TemplateView):
    template_name = 'fush/index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['services'] = Service.objects.filter(is_active=True)[:6]
        context['projects'] = Project.objects.filter(is_active=True)[:3]
        context['testimonials'] = Testimonial.objects.filter(is_active=True)[:4]
        context['recent_news'] = News.objects.filter(is_active=True)[:3]
        return context

class AboutView(TemplateView):
    template_name = 'fush/about.html'

class ServicesView(ListView):
    model = Service
    template_name = 'fush/services.html'
    context_object_name = 'services'
    
    def get_queryset(self):
        return Service.objects.filter(is_active=True)

class ProjectsView(ListView):
    model = Project
    template_name = 'fush/projects.html'
    context_object_name = 'projects'
    paginate_by = 6
    
    def get_queryset(self):
        return Project.objects.filter(is_active=True)

class BlogView(ListView):
    model = BlogPost
    template_name = 'fush/blog.html'
    context_object_name = 'posts'
    paginate_by = 9
    
    def get_queryset(self):
        return BlogPost.objects.filter(is_active=True)

class BlogDetailView(DetailView):
    model = BlogPost
    template_name = 'fush/blog_detail.html'
    context_object_name = 'post'
    
    def get_object(self):
        obj = super().get_object()
        obj.views += 1
        obj.save(update_fields=['views'])
        return obj

class NewsView(ListView):
    model = News
    template_name = 'fush/news.html'
    context_object_name = 'news_list'
    paginate_by = 10
    
    def get_queryset(self):
        return News.objects.filter(is_active=True)

class TestimonialsView(ListView):
    model = Testimonial
    template_name = 'fush/testimonials.html'
    context_object_name = 'testimonials'
    
    def get_queryset(self):
        return Testimonial.objects.filter(is_active=True)

class FAQView(ListView):
    model = FAQ
    template_name = 'fush/faq.html'
    context_object_name = 'faqs'
    
    def get_queryset(self):
        return FAQ.objects.filter(is_active=True).order_by('category', 'order')

class SupportView(TemplateView):
    template_name = 'fush/support.html'

def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone', '')
        company = request.POST.get('company', '')
        subject_type = request.POST.get('subject_type', 'general')
        priority = request.POST.get('priority', 'normal')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        service_interest = request.POST.getlist('service_interest')  # For multi-select
        newsletter = request.POST.get('newsletter') == 'on'
        marketing = request.POST.get('marketing') == 'on'
        
        # Save to database
        contact = ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone if phone else None,
            company=company if company else None,
            subject_type=subject_type,
            priority=priority,
            subject=subject,
            message=message,
            service_interest=service_interest if service_interest else None,
            newsletter_subscription=newsletter,
            marketing_consent=marketing
        )
        
        # Send email (configure email settings for production)
        email_content = f"""
        New Contact Form Submission
        ---------------------------
        Name: {name}
        Email: {email}
        Phone: {phone if phone else 'Not provided'}
        Company: {company if company else 'Not provided'}
        Subject Type: {subject_type}
        Priority: {priority}
        Subject: {subject}
        Services Interested: {', '.join(service_interest) if service_interest else 'None'}
        
        Message:
        {message}
        
        Newsletter Subscription: {'Yes' if newsletter else 'No'}
        Marketing Consent: {'Yes' if marketing else 'No'}
        """
        
        send_mail(
            f'New Contact: {subject}',
            email_content,
            settings.DEFAULT_FROM_EMAIL,
            [settings.DEFAULT_FROM_EMAIL],
            fail_silently=True,
        )
        
        messages.success(request, 'Thank you for your message! We will get back to you within 24-48 hours.')
        return redirect('contact')
    
    return render(request, 'fush/contact.html')

class PolicyDetailView(TemplateView):
    template_name = 'fush/policies/policy_detail.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        slug = self.kwargs.get('slug')
        
        # Create default policy content based on slug
        policy_data = self.get_policy_data(slug)
        context['policy'] = policy_data
        return context
    
    def get_policy_data(self, slug):
        """Return policy data based on slug without requiring database"""
        
        # Default policies content
        policies = {
            'privacy-policy': {
                'title': 'Privacy Policy',
                'slug': 'privacy-policy',
                'content': """
                    <h2>Privacy Policy</h2>
                    <p><strong>Last Updated:</strong> Dec 14, 2025</p>
                    
                    <h3>1. Introduction</h3>
                    <p>FUSH Holding Companies ("we," "our," or "us") is committed to protecting your privacy. This Privacy Policy explains how we collect, use, disclose, and safeguard your information when you visit our website.</p>
                    
                    <h3>2. Information We Collect</h3>
                    <p>We may collect personal information that you voluntarily provide to us when you:</p>
                    <ul>
                        <li>Register on our website</li>
                        <li>Subscribe to our newsletter</li>
                        <li>Fill out a contact form</li>
                        <li>Request information about our services</li>
                    </ul>
                    
                    <h3>3. How We Use Your Information</h3>
                    <p>We use the information we collect to:</p>
                    <ul>
                        <li>Provide and maintain our services</li>
                        <li>Notify you about changes to our services</li>
                        <li>Respond to your inquiries and provide customer support</li>
                        <li>Send you marketing communications</li>
                    </ul>
                    
                    <h3>4. Contact Us</h3>
                    <p>If you have questions about this Privacy Policy, please contact us at:</p>
                    <p><strong>Email:</strong> info@fush.co.tz<br>
                    <strong>Address:</strong> 123 Ferry, Kigamboni,Dar es salaam</p>
                """,
                'last_updated': 'Dec 14, 2025'
            },
            'terms-of-service': {
                'title': 'Terms of Service',
                'slug': 'terms-of-service',
                'content': """
                    <h2>Terms of Service</h2>
                    <p><strong>Last Updated:</strong> Dec 14, 2025</p>
                    
                    <h3>1. Agreement to Terms</h3>
                    <p>By accessing and using the FUSH Holding Companies website, you accept and agree to be bound by these Terms of Service. If you do not agree, please do not use our website.</p>
                    
                    <h3>2. Intellectual Property Rights</h3>
                    <p>All content on this website, including text, graphics, logos, and images, is the property of FUSH Holding Companies and is protected by copyright and intellectual property laws.</p>
                    
                    <h3>3. User Responsibilities</h3>
                    <p>You agree to:</p>
                    <ul>
                        <li>Use the website for lawful purposes only</li>
                        <li>Not engage in any activity that may disrupt the website</li>
                        <li>Not attempt to gain unauthorized access to any part of the website</li>
                    </ul>
                    
                    <h3>4. Limitation of Liability</h3>
                    <p>FUSH Holding Companies shall not be liable for any indirect, incidental, special, consequential, or punitive damages resulting from your use of the website.</p>
                    
                    <h3>5. Contact Information</h3>
                    <p>For questions about these Terms, contact us at:</p>
                    <p><strong>Email:</strong> info@fush.co.tz</p>
                """,
                'last_updated': 'Dec 14, 2025'
            },
            'cookie-policy': {
                'title': 'Cookie Policy',
                'slug': 'cookie-policy',
                'content': """
                    <h2>Cookie Policy</h2>
                    <p><strong>Last Updated:</strong> Dec 14, 2025</p>
                    
                    <h3>1. What Are Cookies</h3>
                    <p>Cookies are small text files that are placed on your computer or mobile device when you visit websites. They help make websites work more efficiently.</p>
                    
                    <h3>2. How We Use Cookies</h3>
                    <p>We use cookies for the following purposes:</p>
                    <ul>
                        <li><strong>Essential Cookies:</strong> Required for basic website functionality</li>
                        <li><strong>Analytics Cookies:</strong> Help us understand how visitors use our website</li>
                        <li><strong>Preference Cookies:</strong> Remember your settings and preferences</li>
                    </ul>
                    
                    <h3>3. Types of Cookies We Use</h3>
                    <ul>
                        <li><strong>Session Cookies:</strong> Temporary cookies that expire when you close your browser</li>
                        <li><strong>Persistent Cookies:</strong> Remain on your device for a set period</li>
                    </ul>
                    
                    <h3>4. Managing Cookies</h3>
                    <p>You can control and manage cookies through your browser settings. However, disabling cookies may affect website functionality.</p>
                    
                    <h3>5. Contact Us</h3>
                    <p>For questions about our Cookie Policy, contact us at:</p>
                    <p><strong>Email:</strong> info@fush.co.tz</p>
                """,
                'last_updated': 'Dec 14, 2025'
            }
        }
        
        # Return the requested policy, or default to privacy policy
        return policies.get(slug, policies['privacy-policy'])
