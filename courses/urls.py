from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.CourseListView.as_view(), name='list'),
    path('grade/<int:pk>/edit/', views.GradeEditView.as_view(), name='grade_edit'),
]
