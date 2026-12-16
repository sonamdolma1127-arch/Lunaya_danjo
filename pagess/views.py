from django.shortcuts import render,redirect
from.models import Hero
from.models import Menu
from.models import Main_course
from.models import Chef_special
from.models import Dessert
from.models import Reservation
def home(request):
    hero=Hero.objects.all()
    menu=Menu.objects.all()
    main_course=Main_course.objects.all()
    chef=Chef_special.objects.all()
    dessert=Dessert.objects.all()
    return render(request, "index.html",{"hero":hero,
                                         "menu":menu,
                                         "main_course":main_course,
                                         "chef":chef,
                                         "dessert":dessert})
def reservation(request):

    if request.method == 'POST':

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        date = request.POST.get("date")
        guest = request.POST.get("guest")
        special = request.POST.get("special", "")

        res = Reservation(
            name=name,
            email=email,
            phone=phone,
            date=date,
            guest=guest,
            special=special
        )

        res.save()

        return redirect('home')

    return render(request, 'index.html')