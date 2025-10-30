from django.urls import path
from student import views 
app_name = "student"

urlpatterns = [
    path("sample/",views.name,name="sample"),
    path('enquiry/', views.enquiry_form, name='enquiry'),
    path('student/', views.verify_mobile, name='stu'),
]