from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views  # Use Django's default login view
from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to the Campus Event Platform</h1>")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # Add a path for the root (homepage)
    path('login/', auth_views.LoginView.as_view(), name='login'),  # Use the default login view
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),  # Logout view
    path('events/', include('event_management.urls')),  # Include event_management URLs
]
