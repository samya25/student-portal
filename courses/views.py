from django.shortcuts import render, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import UpdateView, ListView
from .models import Course, Grade

class GradeEditView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Grade
    fields = ['value', 'comments']
    template_name = 'courses/grade_edit.html'
    permission_required = 'courses.change_grade'
    raise_exception = True

class CourseListView(LoginRequiredMixin, ListView):
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'
