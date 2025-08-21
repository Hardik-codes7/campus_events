from django.shortcuts import render, redirect, get_object_or_404
from .models import Event, Registration
from .forms import EventForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from channels.layers import get_channel_layer  

# View to display event details
def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    attendee_count = event.registration_set.filter(approved=True).count()  
    return render(request, 'event_management/event_detail.html', {
        'event': event,
        'attendee_count': attendee_count,  
    })

# Register for an event
@login_required
def register_for_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    
    if Registration.objects.filter(event=event, user=request.user).exists():
        return redirect('event_detail', event_id=event.id)  

    registration = Registration.objects.create(event=event, user=request.user, approved=False)

    # Notify WebSocket about the new registration
    channel_layer = get_channel_layer()  
    attendee_count = event.registration_set.filter(approved=True).count()  
    channel_layer.group_send(
        f'event_{event_id}',  
        {
            'type': 'send_event_data',
            'event_id': event_id,
            'attendee_count': attendee_count,  
        }
    )

    return redirect('event_detail', event_id=event.id)  
# Event list view
def event_list(request):
    events = Event.objects.all()  
    return render(request, 'event_management/event_list.html', {'events': events})

@login_required
@user_passes_test(lambda u: u.is_staff)  
def create_event(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()  
            return redirect('event_list')  
    else:
        form = EventForm()  

    return render(request, 'event_management/create_event.html', {'form': form})

# Approve a registration 
@login_required
@user_passes_test(lambda u: u.groups.filter(name='Organizer').exists() or u.is_superuser)
def approve_registration(request, registration_id):
    registration = get_object_or_404(Registration, id=registration_id)
    registration.approved = True
    registration.save()
    return redirect('organizer_dashboard')  

# Reject a registration 
@login_required
@user_passes_test(lambda u: u.groups.filter(name='Organizer').exists() or u.is_superuser)
def reject_registration(request, registration_id):
    registration = get_object_or_404(Registration, id=registration_id)
    registration.delete()  # Remove the registration from the database
    return redirect('organizer_dashboard')  # Redirect back to the organizer dashboard

# Organizer dashboard (
@login_required
@user_passes_test(lambda u: u.groups.filter(name='Organizer').exists() or u.is_superuser)
def organizer_dashboard(request):
    
    events = Event.objects.all()

    # Get all registrations for each event 
    event_registration_data = []
    for event in events:
        registrations = Registration.objects.filter(event=event)
        event_registration_data.append({'event': event, 'registrations': registrations})

    return render(request, 'event_management/organizer_dashboard.html', {
        'event_registration_data': event_registration_data
    })
