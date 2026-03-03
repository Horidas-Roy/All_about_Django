from django.urls import path
from tasks.views import managerDashboard,userDashboard,dashboard,test,create_task

urlpatterns = [
    path('dashboard/',dashboard),
    path('manager-dashboard/',managerDashboard),
    path('user-dashboard/',userDashboard),
    path('test/',test),
    path('create_task/',create_task)
]