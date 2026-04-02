from django.shortcuts import render
from django.http import HttpResponse
from .models import mymodel 
from django.shortcuts import get_object_or_404
# Create your views here.
def all_chai(request):
    chais = mymodel.objects.all()
    return render(request,"chai/all_chai.html", {'chais' : chais})

def orders(request):
    return HttpResponse("you can order your chai now ")

def chai_details(request, chai_id):
    chai = get_object_or_404(mymodel, pk=chai_id)
    return render(request,'chai/chai_details.html',{'chai' : chai})
