import os
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from django.core.asgi import get_asgi_application
from event_management.routing import websocket_urlpatterns  # Import the routing for WebSockets

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_events.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter(
            websocket_urlpatterns  # WebSocket routing
        )
    ),
})
