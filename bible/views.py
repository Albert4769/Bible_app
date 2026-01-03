from django.shortcuts import render
from django.http import HttpResponse
import requests

def index(request):
    return HttpResponse("welcome to the Bible API")

def bible_home(request):
    return HttpResponse("This is the /bible route")

def index(request):
    verse_text = ""
    reference = ""

    if request.method == "POST":
        reference = request.POST.get("reference")
        if reference:
            url = f"https://bible-api.com/{reference}"
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                verse_text = data.get("text", "Verse not found.")
            else:
                verse_text = "Error fetching verse."

    context = {
        "verse_text": verse_text,
        "reference": reference
    }
    return render(request, "bible/index.html", context)

