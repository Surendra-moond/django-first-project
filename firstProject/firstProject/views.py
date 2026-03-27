from django.http import HttpResponse
from django.shortcuts import render
def home(request):
    # return HttpResponse("you are at home page of project created by surendra")
     return render(request,'index.html')

def about(request):
    return HttpResponse("this web is created by suru choudhary")


def contact(request):
    return HttpResponse("please contact to suruchoudhary9216@gmail.com")
