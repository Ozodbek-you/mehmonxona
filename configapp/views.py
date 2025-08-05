from django.db import IntegrityError

from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from .forms import *

def index(request):
    user = Users.objects.all()
    employee = Employee.objects.all()
    deal = Deal.objects.all()
    rooms = Rooms.objects.all()

    context = {
        'title': 'Menu',
        'users': user,
        'employee': employee,
        'deal': deal,
        'rooms': rooms
    }
    return render(request, 'index.html', context=context)

def add_employee(request):
    if request.method=='POST':
        form=EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=EmployeeForm()

    return render(request,'add_employee.html',context={"form":form})




def add_users(request):
    if request.method == 'POST':
        user_form = UsersForm(request.POST)
        deal_form = DealForm(request.POST)

        if user_form.is_valid() and deal_form.is_valid():
            seria_id = user_form.cleaned_data.get('seria_id')

            if Users.objects.filter(seria_id=seria_id).exists():
                user_form.add_error('seria_id', 'Bu Seria ID bilan foydalanuvchi mavjud!')
            else:
                try:
                    deal = deal_form.save()
                    user = user_form.save(commit=False)
                    user.deal = deal
                    user.save()
                    return redirect('home')
                except IntegrityError:
                    user_form.add_error(None, 'Bazaga yozishda xatolik yuz berdi.')
    else:
        user_form = UsersForm()
        deal_form = DealForm()

    return render(request, 'add_users.html', {
        'user_form': user_form,
        'deal_form': deal_form
    })


def add_rooms(request):
    if request.method == 'POST':
        form = RoomsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RoomsForm()

    return render(request, 'add_rooms.html', context={'form': form})


def detail_rooms(request, room_id):
    room = get_object_or_404(Rooms, id=room_id)
    context = {
        'room': room
    }
    return render(request, 'detail_rooms.html', context)


def list_rooms(request):
    rooms = Rooms.objects.all()
    context = {
        'rooms': rooms
    }
    return render(request, 'list_rooms.html', context)


def view_users(request):
    user = Users.objects.all()
    context = {
        'user': user
    }
    return render(request, 'view_users.html', context=context)



def view_employee(request):
    employees = Employee.objects.all()
    return render(request, 'view_employee.html', {'employees': employees})

