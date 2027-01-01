from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('services/<slug:slug>/', views.service_detail, name='service_detail'),
    path('how-it-works/', views.how_it_works, name='how_it_works'),
    path('p-map/', views.p_map, name='p_map'),
    path('entertainment/', views.entertainment, name='entertainment'),
    path('crime-and-justice/', views.crime_justice, name='crime_justice'),
    path('contact/', views.contact, name='contact'),
]
