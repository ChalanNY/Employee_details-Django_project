"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from projectapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('forms/',views.prac),
    path('add_emp/',views.emp),
    path('emp_details/',views.emp_details, name='emp1'),
    path('edit_emp_details/<int:id>',views.edit_emp_details,name='edit_emp_details'),
    path('delete_details/<int:id>',views.delete_details,name='delete_details')

]
