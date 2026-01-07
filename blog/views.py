from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
import requests
from .models import Contact

# Create your views here.
url = "https://jsonplaceholder.typicode.com/posts"

def index(request):
    response = requests.get(url)
    data = response.json()
    if request.method== "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        contact = Contact.objects.create(name=name, email= email, message=message)
        messages.success(request, "Message sent successfully")
        return redirect("/")
    return render(request, "index.html", {'data':data})


def detail(request, id):
    response = requests.get(f"{url}/")
    data  = response.json()
    post = next((item for item in data if item['id'] == id), None)

    if not post:
        return render(request, '404.html', status=404)

    return render(request, "generic.html", {"post": post})

