from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from irfan.forms import MesssageForm


def index(request):
  return render(request,"index.html")



def contact(request):
    if request.method == "POST":
            form = MesssageForm(request.POST)
    
            print("POST Request Received")
    
            if form.is_valid():
                print("Form is Valid")
    
                name = form.cleaned_data["name"]
                email = form.cleaned_data["email"]
                subject = form.cleaned_data["subject"]
                message = form.cleaned_data["message"]
    
                send_mail(
                        subject=subject,
                        message=f"""
    Name: {name}
    Email: {email}
    
    Message:
    {message}
    """,
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[settings.DEFAULT_FROM_EMAIL],
                        fail_silently=False,
                    )
                return redirect("contact")
    else:
            form = MesssageForm()
    
    return render(request, "contact.html", {"form": form})