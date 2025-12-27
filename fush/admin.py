from django.contrib import admin
from django_summernote.admin import SummernoteModelAdmin
# Make sure to import Policy
from .models import Service, Project, BlogPost, News, Testimonial, FAQ, ContactMessage, Policy
from django.utils.html import format_html
from django.utils.safestring import mark_safe

# Custom Filters
class ActiveFilter(admin.SimpleListFilter):
    title = 'Active Status'
    parameter_name = 'is_active'
    
    def lookups(self, request, model_admin):
        return (
            ('active', 'Active'),
            ('inactive', 'Inactive'),
        )
    
    def queryset(self, request, queryset):
        if self.value() == 'active':
            return queryset.filter(is_active=True)
        if self.value() == 'inactive':
            return queryset.filter(is_active=False)

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title', 'description']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'client_name', 'completion_date', 'is_active']
    list_filter = ['completion_date', 'is_active']
    search_fields = ['title', 'client_name', 'technologies']

@admin.register(BlogPost)
class BlogPostAdmin(SummernoteModelAdmin):
    list_display = ['title', 'author', 'published_date', 'views', 'is_active']
    list_filter = ['published_date', 'is_active']
    search_fields = ['title', 'content', 'author']
    prepopulated_fields = {'slug': ('title',)}
    summernote_fields = ('content',)

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'date', 'source', 'is_active']
    list_filter = ['date', 'is_active']
    search_fields = ['title', 'content']

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['client_name', 'company', 'rating', 'is_active']
    list_filter = ['rating', 'is_active']
    search_fields = ['client_name', 'company', 'content']

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'category', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['category', 'is_active']
    search_fields = ['question', 'answer']

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone_preview', 'subject_preview', 'message_preview', 'status_badge', 'created_at']
    list_filter = ['is_read', 'created_at', 'subject_type', 'priority']
    search_fields = ['name', 'email', 'subject', 'message', 'phone']
    readonly_fields = ['name', 'email', 'phone', 'company', 'subject_type', 'priority', 
                      'subject', 'message_display', 'service_interest', 'newsletter_subscription', 
                      'marketing_consent', 'created_at']
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'phone', 'company')
        }),
        ('Message Details', {
            'fields': ('subject_type', 'priority', 'subject', 'message_display')
        }),
        ('Additional Information', {
            'fields': ('service_interest', 'newsletter_subscription', 'marketing_consent')
        }),
        ('Meta Data', {
            'fields': ('is_read', 'created_at', 'updated_at')
        }),
    )
    
    def phone_preview(self, obj):
        if obj.phone:
            return format_html(f'<i class="fas fa-phone text-primary me-2"></i> {obj.phone}')
        return format_html('<span class="text-muted">No phone</span>')
    phone_preview.short_description = 'Phone'
    
    def subject_preview(self, obj):
        if len(obj.subject) > 30:
            return f"{obj.subject[:30]}..."
        return obj.subject
    subject_preview.short_description = 'Subject'
    
    def message_preview(self, obj):
        """Display truncated message in list view"""
        if len(obj.message) > 50:
            return f"{obj.message[:50]}..."
        return obj.message
    message_preview.short_description = 'Message Preview'
    
    def status_badge(self, obj):
        if obj.is_read:
            return format_html('<span class="badge bg-secondary">Read</span>')
        return format_html('<span class="badge bg-primary">Unread</span>')
    status_badge.short_description = 'Status'
    
    def message_display(self, obj):
        """Display full message with formatting in detail view"""
        return format_html(f'<div style="white-space: pre-wrap; background: #f8f9fa; padding: 15px; border-radius: 5px; margin: 10px 0;">{obj.message}</div>')
    message_display.short_description = 'Full Message'
    
    def has_add_permission(self, request):
        return False

@admin.register(Policy)  # This line was causing the error
class PolicyAdmin(SummernoteModelAdmin):
    list_display = ['title', 'last_updated', 'is_active']
    list_editable = ['is_active']
    prepopulated_fields = {'slug': ('title',)}
    summernote_fields = ('content',)