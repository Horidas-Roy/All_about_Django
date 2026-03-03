from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("Welcome to the Tasks App")

def dashboard(request):
    return render(request,'dashboard/dashboard.html')

def managerDashboard(request):
    return render(request,'dashboard/manager-dashboard.html')

def userDashboard(request):
    return render(request,'dashboard/user-dashboard.html')

def test(request):
    context = {
        "names":['Horidas','Milon','Roy']
    }
    return render(request,'test.html',context)

def create_task(request):
    return render(request,"task_form.html")