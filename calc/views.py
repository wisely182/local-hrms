from django.shortcuts import render
from django.http import HttpResponse
from .models import Room
from .forms import RoomForm

# Create your views here.
rooms=[
    {'id': 1,'name':'Murari Wisely'},
    {'id': 2,'name':'EPI Harish'},
    {'id': 3,'name':'yaganti upendra'},
    {'id': 4,'name':'Mohamad Roshan Ali'},
    {'id': 5,'name':'Munaganti Vignesh'},

]
def home(request):
    rooms=Room.objects.all()
    return render(request,'home.html',{'rooms':rooms})
def add(request):
    val1=int(request.POST['num1'])
    val2=int(request.POST['num2'])
    res=val1+val2
    return render(request,'result.html',{'result':res})
def room(request,pk):
    room=Room.objects.get(id=pk)
    context={'room':room}
    return render(request,'room.html',context)
