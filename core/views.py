# core/views.py
from django.shortcuts import render
from django.views.generic import RedirectView
from django.urls import reverse_lazy

# Option 1: Home page view (if you want a landing page)
def home(request):
    return render(request, 'core/home.html')


# Option 2: Redirect root URL to student dashboard
class RootRedirectView(RedirectView):
    # Change 'students:dashboard' if your dashboard URL is different
    pattern_name = 'accounts:dashboard'
    permanent = False
