import json
from channels.generic.websocket import AsyncWebsocketConsumer
from .models import Event, Registration

class EventConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Get the event ID from the WebSocket URL
        self.event_id = self.scope['url_route']['kwargs']['event_id']  # Capture event_id from URL pattern
        self.room_group_name = f'event_{self.event_id}'  # Unique group name for each event

        # Join WebSocket group for the specific event
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        # Leave the WebSocket group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # Receive event data from WebSocket 
    async def receive(self, text_data):
        data = json.loads(text_data)
        event_id = data['event_id']

        # Get the event and attendee count
        event = Event.objects.get(id=event_id)
        attendee_count = Registration.objects.filter(event=event, approved=True).count()

        # Send updated attendee count to WebSocket group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'send_event_data',  
                'event_id': event_id,
                'attendee_count': attendee_count,
            }
        )

    # Receive message from WebSocket group (real-time updates)
    async def send_event_data(self, event_data):
        # Send the updated event data to the WebSocket
        await self.send(text_data=json.dumps(event_data))
