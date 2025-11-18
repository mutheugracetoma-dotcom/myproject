from django.urls import path
from myapp import views

urlpatterns = [


path('',views.index, name='home'),
    path('about us/',views.about,name="about us"),
    path('contact/',views.contact,name="contact"),
    path('services/',views.services ,name="services"),
    path('gallery/',views.gallery ,name="gallery"),

]
