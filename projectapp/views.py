from django.shortcuts import render, redirect
from projectapp.models import author
from projectapp.models import book
from django.http import HttpResponse
from projectapp.models import Details
from projectapp.models import Employee

# Create your views here.
# def book_data(request):
#     bk=book.objects.all()
#     return render(request,'project.html',{'key':bk})

# def prac(request):
#     if request.method=='POST':
#         name=request.POST.get('name')
#         age=request.POST.get('age')
#         location=request.POST.get('location')
#         ph_no=request.POST.get('ph_no')
#         Details.objects.create(name=name,age=age,location=location,ph_no=ph_no)
#         return HttpResponse('Author  has been added succesfully')
#     return render(request,'practice.html')

def emp(request):
    if request.method=='POST':
        name=request.POST.get('name')
        dep=request.POST.get('dep')
        role=request.POST.get('role')
        sal=request.POST.get('sal')
        Employee.objects.create(name=name,dep=dep,role=role,sal=sal)
        return redirect(emp_details)
    return render(request,'practice.html')

def emp_details(request):
    det=Employee.objects.all()
    return render(request,'emp_det.html',{'key':det})

def edit_emp_details(request,id):
    de=Employee.objects.get(id=id)
    if request.method=='POST':
        de.name=request.POST.get('name')
        de.dep=request.POST.get('dep')
        de.role=request.POST.get('role')
        de.sal=request.POST.get('sal')
        de.save()
        return redirect(emp_details)
    return render(request,'edit_emp_details.html',{'key':de})

def delete_details(request, id):
    de=Employee.objects.get(id=id)
    de.delete()
    return redirect(emp_details)
