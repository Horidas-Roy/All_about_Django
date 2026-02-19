from django.urls import path
from tasks.views import managerDashboard,userDashboard,dashboard

urlpatterns = [
    path('dashboard/',dashboard),
    path('manager-dashboard/',managerDashboard),
    path('user-dashboard/',userDashboard)
]