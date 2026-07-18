from django.shortcuts import render
from .models import Notice, Download


def home(request):
    notices = Notice.objects.order_by("-created_at")[:5]
    downloads = Download.objects.order_by("-uploaded_at")[:5]

    return render(request, "home/index.html", {
        "notices": notices,
        "downloads": downloads,
    })


def about(request):
    return render(request, "home/about.html")


def services(request):
    return render(request, "home/services.html")


def contact(request):
    return render(request, "home/contact.html")
