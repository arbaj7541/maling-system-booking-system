from django.shortcuts import render
from mysite.forms import ContactForm
from .forms import ContactForm,RegistrationForm,EnquiryForm,LoginForm
from django.contrib import messages

import ssl
ssl._create_default_https_context = ssl._create_unverified_context
# Create your views here.

from django.conf import settings
from django.core.mail import send_mail,BadHeaderError


from django.shortcuts import render,redirect
# Create your views here.
from .forms import ContactForm
def home(request):
    return render(request,"index.html",{}) 

def contact(request):
    form = ContactForm(request.POST or None)

    if form.is_valid():
        form_email = form.cleaned_data.get("email")
        form_message = form.cleaned_data.get("message")
        form_full_name = form.cleaned_data.get("full_name")

        subject = "Site Contact Form"
        from_email = settings.EMAIL_HOST_USER
        to_email = [settings.EMAIL_HOST_USER,form_email]

        contact_message = f"{form_full_name}: {form_message} via {form_email}"

        send_mail(subject, contact_message, from_email, to_email, fail_silently=False)

        messages.success(request, "Your message has been sent successfully!")

        return redirect('home')

    return render(request, "contact.html", {"form": form})



def success(request):
    return render(request,'success.html') 

def registration(request):
    registration= RegistrationForm
    return render(request ,"registration.html",{'form':registration})


def login(request):
    login = LoginForm
    return render(request ,"login.html",{'form':login})   

def enquiry(request):
    enquiry=EnquiryForm
    return render(request , "enquiry.html",{'form':enquiry})






# yugv glrb cidr upzy