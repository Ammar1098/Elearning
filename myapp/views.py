from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils.safestring import mark_safe
from .models import Contact, Blog, Category, Tag
import html



def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def career(request):
    return render(request, 'career.html')

def contentdevelopment(request):
    return render(request, 'contentdevelopment.html')

def InstructionalDesign(request):
    return render(request, 'InstructionalDesign.html')

def MultimediaIntegration(request):
    return render(request, 'MultimediaIntegration.html')

def AssessmentEvalution(request):
    return render(request, 'AssessmentEvalution.html')

def LMSIntegration(request):
    return render(request, 'LMSIntegration.html')

def blogs(request):
    # optional: slight optimization
    blog_list = Blog.objects.all().select_related('category').prefetch_related('tags')
    return render(request, "blog.html", {"blogs": blog_list})


def contact(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        message = request.POST.get("message")

        Contact.objects.create(
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            email=email,
            message=message
        )

        messages.success(request, "Your message has been submitted successfully!")
        return redirect("contact")

    return render(request, "contact.html")


def blogdetails(request, id):
    blog = get_object_or_404(Blog, id=id)

    # Convert any HTML entities (&lt;b&gt; etc.) back to real tags and mark safe
    content_html = mark_safe(html.unescape(blog.content or ""))

    categories = Category.objects.all()
    tags = Tag.objects.all()
    popular_posts = Blog.objects.order_by('-created_at')[:3]

    return render(request, 'blogdetails.html', {
        'blog': blog,
        'content_html': content_html,   # <-- use this in the template
        'categories': categories,
        'tags': tags,
        'popular_posts': popular_posts,
    })


