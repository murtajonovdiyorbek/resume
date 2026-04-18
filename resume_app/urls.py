from django.urls import path
from resume_app import views

app_name = 'resume'

urlpatterns = [
    path('', views.index, name='index'),
]
