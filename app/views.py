from django.shortcuts import render, redirect
from .models import Movie

def home(request):
    return render(request, 'index.html')
def create_view(request):
    if request.method == "POST":
        Movie.objects.create(
            title = request.POST.get("title"),
            year = request.POST.get("year"),
            genre = request.POST.get("genre"),
            desc = request.POST.get("desc"),
            duration = request.POST.get("duration")
        )
        return redirect("index.html")
    return render(request, 'index.html')


