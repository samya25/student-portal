from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('my_grades/', views.my_grades, name='my_grades'),
    path('profile/<int:pk>/', views.profile_detail, name='profile'),
        path('', views.student_home, name='home'),
        path('enrollments/', views.enrollments, name='enrollments'),
]
