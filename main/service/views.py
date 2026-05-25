from django.shortcuts import render
from service.models import Services
from django.http import JsonResponse
from django.core.paginator import Paginator

"""def ServicePage(request):
    serviceData = list(Services.objects.all().values().order_by('-service_title'))[:1]
    
    data = {
        'serviceData': serviceData
    }

    return JsonResponse(data)"""




"""def ServicePage(request):
    search_query = request.GET.get('q', '')  
    # Filter services containing the search query in the title
    serviceData = Services.objects.filter(service_title__icontains=search_query).order_by('-service_title')
    return render(request, "services.html", {"serviceData": serviceData, "search_query": search_query})
"""
def ServicePage(request):
    serviceData = Services.objects.all()
    paginator = Paginator(serviceData,2)
    page_number = request.GET.get('page')
    serviceDataFinal = paginator.get_page(page_number)
    return render(request, "services.html", {"serviceDataFinal": serviceDataFinal})


