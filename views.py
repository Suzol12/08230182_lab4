
from django.shortcuts import render

def index(request):
    return render(request, 'sgJourney/index.html')

def aboutMe(request):
    return render(request, 'sgJourney/aboutMe.html')
