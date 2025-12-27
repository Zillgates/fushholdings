from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from django.utils import timezone
from datetime import timedelta
from django.db.models import Count, Q
from .models import *

class FushAdminDashboard(admin.AdminSite):
    site_header = "FUSH Holding Companies"
    site_title = "FUSH Admin"
    index_title = "Dashboard"
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('dashboard/', self.admin_view(self.dashboard_view), name='dashboard'),
        ]
        return custom_urls + urls
    
    def dashboard_view(self, request):
        # Calculate stats
        total_services = Service.objects.count()
        total_projects = Project.objects.count()
        total_blog_posts = BlogPost.objects.count()
        total_testimonials = Testimonial.objects.count()
        unread_messages = ContactMessage.objects.filter(is_read=False).count()
        
        # Recent activities
        recent_projects = Project.objects.order_by('-created_at')[:5]
        recent_messages = ContactMessage.objects.order_by('-created_at')[:5]
        recent_posts = BlogPost.objects.order_by('-published_date')[:5]
        
        # Get active vs inactive counts
        active_services = Service.objects.filter(is_active=True).count()
        active_projects = Project.objects.filter(is_active=True).count()
        
        context = {
            **self.each_context(request),
            'title': 'Dashboard',
            'total_services': total_services,
            'total_projects': total_projects,
            'total_blog_posts': total_blog_posts,
            'total_testimonials': total_testimonials,
            'unread_messages': unread_messages,
            'recent_projects': recent_projects,
            'recent_messages': recent_messages,
            'recent_posts': recent_posts,
            'active_services': active_services,
            'active_projects': active_projects,
            'opts': self._registry[Service].model._meta,
        }
        return render(request, 'admin/dashboard.html', context)

# Use this in your urls.py
# admin.site = FushAdminDashboard()