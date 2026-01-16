
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Employee


class EmployeeAPITests(APITestCase):

    def setUp(self):
        # Create user for JWT authentication
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass555"
        )

        # Get JWT token
        response = self.client.post(
            "/api/token/",
            {
                "username": "testuser",
                "password": "testpass555"
            },
            format="json"
        )
        self.token = response.data["access"]

        # Set authorization header
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.token}"
        )

    def test_create_employee(self):
        """Create employee successfully"""
        data = {
            "name": "John Doe",
            "email": "john@test.com",
            "department": "Engineering",
            "role": "Developer"
        }
        response = self.client.post(
            "/api/employees/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Employee.objects.count(), 1)

    def test_duplicate_email_not_allowed(self):
        """Duplicate email should fail"""
        Employee.objects.create(
            name="John",
            email="john@test.com"
        )

        data = {
            "name": "Another John",
            "email": "john@test.com"
        }
        response = self.client.post(
            "/api/employees/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_employee(self):
        """Retrieve employee"""
        emp = Employee.objects.create(
            name="Jane",
            email="jane@test.com"
        )

        response = self.client.get(
            f"/api/employees/{emp.id}/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Jane")

    def test_delete_employee(self):
        """Delete employee"""
        emp = Employee.objects.create(
            name="Mark",
            email="mark@test.com"
        )

        response = self.client.delete(
            f"/api/employees/{emp.id}/"
        )

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Employee.objects.count(), 0)    