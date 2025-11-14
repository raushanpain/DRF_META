#!/bin/bash

# Script to test the Little Lemon API endpoints

echo "Testing Little Lemon Restaurant API"
echo "==================================="

# Test home page
echo "1. Testing home page..."
curl -s http://127.0.0.1:8000/api/ | head -n 10
echo -e "\n"

# Register a new user
echo "2. Registering a new user..."
curl -s -X POST http://127.0.0.1:8000/auth/users/ \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpass123", "email": "test@example.com"}'
echo -e "\n"

# Login to get token
echo "3. Logging in to get JWT token..."
LOGIN_RESPONSE=$(curl -s -X POST http://127.0.0.1:8000/auth/token/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpass123"}')
  
echo "Login response: $LOGIN_RESPONSE"
TOKEN=$(echo $LOGIN_RESPONSE | grep -o '"auth_token":"[^"]*"' | cut -d'"' -f4)
echo "Token: $TOKEN"
echo -e "\n"

# Test menu items (requires authentication)
echo "4. Testing menu items endpoint..."
curl -s -H "Authorization: JWT $TOKEN" http://127.0.0.1:8000/api/menu-items/ | head -n 5
echo -e "\n"

# Test bookings (requires authentication)
echo "5. Testing bookings endpoint..."
curl -s -H "Authorization: JWT $TOKEN" http://127.0.0.1:8000/api/booking/ | head -n 5
echo -e "\n"

echo "API testing completed!"