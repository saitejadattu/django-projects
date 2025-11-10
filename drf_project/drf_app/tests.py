from django.test import TestCase, Client
from django.urls import reverse
from .models import UClone, MyUser
from rest_framework import status
# Create your tests here.
class TestingModels(TestCase):
    def setUp(self):
        self.clone = UClone(title="mine")
    def test_object_insertion(self):
        self.assertEqual(self.clone.title, "mine")
        self.assertNotEqual(self.clone.title, "mie")


class UserTestingViews(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = MyUser.objects.create(email= "fun@gmail.com", password="fun")

    def test_signup_view(self):
        response = self.client.post(reverse("signup"), {"email": "fun@gmail.com", "password":"fun"})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["msg"], "register successful")

    def test_login_view(self):
        response = self.client.post(reverse("login"), {"email":"fun@gmail.com", "password":"fun"})
        print(response.content.decode())
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("login successful", response.content.decode())
        