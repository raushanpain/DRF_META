Little Lemon Restaurant API

API Endpoints:

1. Menu Items:
   - GET /api/menu-items/ - List all menu items (requires authentication)
   - POST /api/menu-items/ - Create a new menu item (requires authentication)
   - GET /api/menu-items/{id}/ - Retrieve a specific menu item (requires authentication)
   - PUT/PATCH /api/menu-items/{id}/ - Update a specific menu item (requires authentication)
   - DELETE /api/menu-items/{id}/ - Delete a specific menu item (requires authentication)

2. Bookings:
   - GET /api/booking/ - List all bookings (requires authentication)
   - POST /api/booking/ - Create a new booking (requires authentication)
   - GET /api/booking/{id}/ - Retrieve a specific booking (requires authentication)
   - PUT/PATCH /api/booking/{id}/ - Update a specific booking (requires authentication)
   - DELETE /api/booking/{id}/ - Delete a specific booking (requires authentication)

3. Authentication:
   - POST /auth/users/ - Register a new user
   - POST /auth/token/login/ - Login and get JWT token
   - POST /auth/token/logout/ - Logout

4. Admin Interface:
   - GET /admin/ - Django admin interface

To test the API:
1. Register a new user using /auth/users/
2. Login using /auth/token/login/ to get a JWT token
3. Use the token in the Authorization header for authenticated requests:
   Authorization: JWT <your_token_here>