from django.shortcuts import render
from mysite.forms import ContactForm

# Create your views here.

def index(request):
    return render(request,'index.html',{})

def about(request):
    return render(request,'about.html',{})

def post(request):
    return render(request,'post.html',{})

def contact(request):
    contact=ContactForm
    return render(request,'contact.html',{'form':contact})



