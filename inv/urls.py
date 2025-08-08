"""
URL configuration for inv project.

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

from adminview.views import importar_excel, registro_manual, editar_equipo
from publicview.views import  viewtable, reports

urlpatterns = [
    path('admin/', admin.site.urls),
    path('manual/import', importar_excel, name = 'manual_epc'),
    path('manual/form', registro_manual, name='registro_manual'),
    path('editar_equipo/<int:id>/', editar_equipo, name='editar_equipo'),
    path('public/endpointsinventory', viewtable, name='endpoints_inventory'),
    path('public/reports/<int:id>/', reports, name='endpoints_reports'),


]
