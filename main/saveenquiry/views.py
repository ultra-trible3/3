from django.shortcuts import render
from .models import contacteENQUIRY
# Create your views here.
from django.shortcuts import render
from .models import contacteENQUIRY

def saveenquiry(request):
    if request.method == "POST":

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        websitelink = request.POST.get('websitelink')
        message = request.POST.get('message')

        contacteENQUIRY.objects.create(
            name=name,
            email=email,
            phone=phone,
            websitelink=websitelink,
            message=message
        )

        return render(request,"enquiry.html",{"success":True})

    return render(request,"enquiry.html")