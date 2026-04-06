from django.shortcuts import render, redirect


# Create your views here.
def adminapphomepage(request):
    return render(request,'adminapp/projecthomepage.html')

def printer(request):
    user_input=""
    if request.method=="POST":
        user_input=request.POST['klu']
        a1={'klu':user_input}
    return render(request,'adminapp/printer.html')

def timetable(request):
    return render(request,'adminapp/timetable.html')

import pytz
import datetime
def time1(request):
    if request.method=='POST':
        klu=request.POST.get('klu')
        time1=pytz.timezone(klu)
        print("Current Time is: ",datetime.datetime.now(time1))
        # a2={'time1':time1}
    return render(request,'adminapp/time1.html')

from django.shortcuts import render, redirect
from .forms import UserForm1

def signup(request):
    if request.method == 'POST':
        form = UserForm1(request.POST)
        if form.is_valid():
            form.save()
            return redirect('adminapphomepage')
    else:
        form = UserForm1()

    return render(request, 'adminapp/signup.html', {'form': form})