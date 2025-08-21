from django.urls import path
from . import views

urlpatterns = [
    # Event-related URLs
    path('', views.event_list, name='event_list'),  # Event list page
    path('event/<int:event_id>/', views.event_detail, name='event_detail'),  # Event detail page
    path('event/create/', views.create_event, name='create_event'),  # Event creation page (restricted to organizers and admins)
    path('event/register/<int:event_id>/', views.register_for_event, name='register_for_event'),  # Register for event URL
    
    # Registration approval/rejection URLs for organizers
    path('register/approve/<int:registration_id>/', views.approve_registration, name='approve_registration'),
    path('register/reject/<int:registration_id>/', views.reject_registration, name='reject_registration'),

    # Organizer dashboard
    path('organizer/dashboard/', views.organizer_dashboard, name='organizer_dashboard'),  # Dashboard for organizers

    path('create/', views.create_event, name='create_event'),

]

