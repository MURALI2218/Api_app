from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
# Create your views here.
from django.views import View
import requests
from django.http import JsonResponse
import time

def apifunction(request):
    start = time.time()
    url = "https://holiday-tours.onrender.com/api/v1/bookings/"

    try:
        response = requests.get(url)
        response.raise_for_status()
        print("Time:", time.time() - start)
        return render(request, "index.html", {"bookings": response.json()})

    except requests.RequestException as e:
        return JsonResponse(
            {"error": "Failed to fetch API", "details": str(e)},
            status=500
        )