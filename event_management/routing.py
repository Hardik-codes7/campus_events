from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    re_path(r'ws/event_updates/', consumers.EventConsumer.as_asgi()),  # WebSocket route for event updates
]
