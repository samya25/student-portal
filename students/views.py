from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import StudentProfile, Enrollment
from django.shortcuts import render


@login_required
def dashboard(request):
    """Student home page after login"""
    return render(request, 'students/dashboard.html')

@login_required
def my_grades(request):
    """View grades of the logged-in student"""
    profile = get_object_or_404(StudentProfile, user=request.user)
    enrollments = Enrollment.objects.filter(student=profile).select_related('course')
    return render(request, 'students/my_grades.html', {'enrollments': enrollments})

@login_required
def profile_detail(request, pk):
    """View a specific student profile"""
    profile = get_object_or_404(StudentProfile, pk=pk)
    return render(request, 'students/profile.html', {'profile': profile})
def student_home(request):
    return render(request, 'students/home.html'
    )
def enrollments(request):
    # Replace with actual logic
    return render(request, 'students/enrollments.html')