# Campus Events Platform

A Django-based web application for managing and showcasing campus events.  
This project includes event creation, approval, organizer dashboard, and real-time updates with Django Channels.

---

## Features
- User authentication (login/logout)
- Create and manage events
- Event approval workflow for organizers/admins
- Event listing with details
- Real-time updates using WebSockets (Django Channels + Redis)
- Admin dashboard for event management

---

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/campus_events.git
   cd campus_events
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Linux/Mac
   venv\Scripts\activate    # On Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Run development server**:
   ```bash
   python manage.py runserver
   ```

---

## Running with WebSockets (Channels + Redis)

Make sure Redis is installed and running on your system:

```bash
redis-server
```

Then run Django with ASGI for Channels support:

```bash
daphne -b 127.0.0.1 -p 8000 campus_events.asgi:application
```

---

## Usage
- Visit `http://127.0.0.1:8000/` for homepage
- Login at `/login/`
- Add new events at `/events/create/`
- View event list at `/events/`

---

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

---

## License
[MIT](LICENSE)