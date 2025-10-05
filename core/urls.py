from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from students.views import student_home  # import your view here

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include(('accounts.urls', 'accounts'), namespace='accounts')),
    path('students/', include(('students.urls', 'students'), namespace='students')),
    path('courses/', include(('courses.urls', 'courses'), namespace='courses')),
    
    # Root URL: either render student_home or redirect to dashboard
    path('', student_home, name='home'),
    # OR if you prefer redirecting instead of rendering a view, remove the above line and uncomment below:
    # path('', RedirectView.as_view(pattern_name='students:dashboard', permanent=False)),
]
