from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='index'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('career/', views.career, name='career'),
    path('blogs/', views.blogs, name='blogs'),
    path('blogdetails/<int:id>/', views.blogdetails, name='blogdetails'),
    path('contact/', views.contact, name='contact'),
    path('contentdevelopment/', views.contentdevelopment, name='contentdevelopment'),
    path('InstructionalDesign/', views.InstructionalDesign, name='InstructionalDesign'),
    path('MultimediaIntegration/', views.MultimediaIntegration, name='MultimediaIntegration'),
    path('AssessmentEvalution/', views.AssessmentEvalution, name='AssessmentEvalution'),
    path('LMSIntegration/', views.LMSIntegration, name='LMSIntegration'),
]
