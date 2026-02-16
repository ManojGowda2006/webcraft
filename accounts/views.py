from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
def accounts_view(request):
    return JsonResponse({'message': "Accounts view"})