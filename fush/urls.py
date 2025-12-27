from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('services/', views.ServicesView.as_view(), name='services'),
    path('projects/', views.ProjectsView.as_view(), name='projects'),
    path('blog/', views.BlogView.as_view(), name='blog'),
    path('blog/<slug:slug>/', views.BlogDetailView.as_view(), name='blog_detail'),
    path('news/', views.NewsView.as_view(), name='news'),
    path('testimonials/', views.TestimonialsView.as_view(), name='testimonials'),
    path('contact/', views.contact_view, name='contact'),
    path('support/', views.SupportView.as_view(), name='support'),
    path('faq/', views.FAQView.as_view(), name='faq'),
    path('policies/<slug:slug>/', views.PolicyDetailView.as_view(), name='policy_detail'),
]