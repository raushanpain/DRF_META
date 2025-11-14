from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import Menu, Booking


class MenuTestCase(TestCase):
    def setUp(self):
        # Create a test user
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Create a test client
        self.client = APIClient()
        
        # Create test menu items
        self.menu_item = Menu.objects.create(
            title='Test Pizza',
            price=12.99,
            inventory=10
        )
        
        # Create test booking
        self.booking = Booking.objects.create(
            name='Test Customer',
            no_of_guests=4,
            booking_date='2025-12-25T18:00:00Z'
        )
    
    def test_get_menu_items(self):
        # Test retrieving menu items
        response = self.client.get('/api/menu-items/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        
        # Authenticate and test again
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get('/api/menu-items/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_create_menu_item(self):
        # Test creating a menu item
        self.client.login(username='testuser', password='testpass123')
        data = {
            'title': 'Burger',
            'price': '9.99',
            'inventory': 5
        }
        response = self.client.post('/api/menu-items/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Menu.objects.count(), 2)
        self.assertEqual(float(Menu.objects.get(title='Burger').price), 9.99)
        
    def test_get_bookings(self):
        # Test retrieving bookings
        response = self.client.get('/api/booking/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        
        # Authenticate and test again
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get('/api/booking/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_create_booking(self):
        # Test creating a booking
        self.client.login(username='testuser', password='testpass123')
        data = {
            'name': 'New Customer',
            'no_of_guests': 6,
            'booking_date': '2025-12-26T19:00:00Z'
        }
        response = self.client.post('/api/booking/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 2)
        self.assertEqual(Booking.objects.get(name='New Customer').no_of_guests, 6)
