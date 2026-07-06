from django.shortcuts import render
from . import models

# Create your views here.
def home(request):
    if request.method=='POST':
        name=request.POST.get("name")
        age=request.POST.get("age")
        email=request.POST.get("email")
        course=request.POST.get("course")
        city=request.POST.get("city")
        fee=request.POST.get("fee")
        print(name,age,email,course,city,fee)
        student=models.Student(name=name,age=age,email=email,
                               course=course,city=city,fee=fee)
        student.save()
        data={
            'records':[name,age,email,course,city,fee]
        }
        return render(request,'home.html',data)
    return render(request, 'home.html')
