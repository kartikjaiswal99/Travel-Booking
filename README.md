# Travel Booking Application

A Django web application for booking flights, trains, and buses.

## Features

- User registration and authentication
- Search and book travel options (flights, trains, buses)
- View and manage bookings
- Admin panel for managing travel options
- Responsive design with Bootstrap

## Technology Stack

- **Backend**: Django 5.2.5
- **Database**: MySQL (managed via Aiven Cloud in production)
- **Deployment**: AWS EC2 using Gunicorn as the WSGI server

## Quick Setup

### Prerequisites
- Python 3.8+
- Virtual environment

### Installation
```bash
# Navigate to project
cd /home/kartik/Desktop/Travel_book

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start development server
python manage.py runserver
```

## Live Demo

**Production**: https://kartik.micro-scale.software

## Project Structure

```
Travel_book/
├── travel_booking_project/    # Main project settings
├── accounts/                  # User management
├── travel/                    # Travel booking logic
├── templates/                 # HTML templates
├── static/                    # CSS file
└── manage.py                  # Django management
```

## Key URLs

- `/` - Home page with search
- `/accounts/signup/` - User registration
- `/accounts/login/` - User login
- `/my-bookings/` - View user bookings
- `/admin/` - Admin panel

