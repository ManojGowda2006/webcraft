from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
def cms_view(request):
    return JsonResponse({'message': "CMS view"})