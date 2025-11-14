# Little Lemon Restaurant API

This is a Django REST API for the Little Lemon restaurant, demonstrating full back-end development skills.

## Features

- User authentication with JWT tokens
- Menu management (CRUD operations)
- Booking management (CRUD operations)
- RESTful API design
- Unit tests

## Technologies Used

- Django 5.2
- Django REST Framework
- Djoser for authentication
- SimpleJWT for JWT token management
- SQLite database (can be configured for MySQL)

## API Endpoints

### Authentication
- `POST /auth/users/` - Register a new user
- `POST /auth/token/login/` - Login and get JWT token
- `POST /auth/token/logout/` - Logout

### Menu Items
- `GET /api/menu-items/` - List all menu items
- `POST /api/menu-items/` - Create a new menu item
- `GET /api/menu-items/{id}/` - Retrieve a specific menu item
- `PUT/PATCH /api/menu-items/{id}/` - Update a specific menu item
- `DELETE /api/menu-items/{id}/` - Delete a specific menu item

### Bookings
- `GET /api/booking/` - List all bookings
- `POST /api/booking/` - Create a new booking
- `GET /api/booking/{id}/` - Retrieve a specific booking
- `PUT/PATCH /api/booking/{id}/` - Update a specific booking
- `DELETE /api/booking/{id}/` - Delete a specific booking

## Setup Instructions

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `python manage.py migrate`
4. Create a superuser: `python manage.py createsuperuser`
5. Run the server: `python manage.py runserver`

## Testing

Run the unit tests with: `python manage.py test`

## Database Configuration

The project is currently configured to use SQLite for simplicity. To configure MySQL:

1. Install mysqlclient: `pip install mysqlclient`
2. Update the DATABASES setting in `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'your_database_name',
        'USER': 'your_database_user',
        'PASSWORD': 'your_database_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```# DRF_META
# DRF_META
# DRF_META
# DRF_META
# DRF_META
# DRF_META
# DRF_META
# DRF_META
