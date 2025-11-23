from django.shortcuts import render
from .models import BannerModel
from .models import Notemodel
from .models import AboutMe
# Create your views here.

def Home_View(request):
    banner = BannerModel.objects.all()
    note   = Notemodel.objects.all()[:1]
    about  = AboutMe.objects.all()[:2]
    contex = {
        'banner': banner,
        'note'  : note,
        'about' : about,
    }
    return render(request, 'index.html', contex)