from django.http import HttpResponse
from django.shortcuts import render
def home(request):
    # return HttpResponse("you are at home page of project created by surendra")
     return render(request,'index.html')

def about(request):
    return HttpResponse("this web is created by suru choudhary")


def contact(request):
    return HttpResponse("please contact to suruchoudhary9216@gmail.com")

def settings(request):
    return HttpResponse("you are in the account settings")

def accounts(request):
    return HttpResponse("here you can see your accoutn details")

def help(request):
    return HttpResponse("complain about our flows ")