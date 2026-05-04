from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from models import Book
from serializers import BookSerializer

from book.models import Comment
from book.serializers import CommentSerializer


class BookTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='shohruh_uz0810', password='111')
        self.comment1 = Book.objects.create(title='Atom odatlari', author='Anvar Obidjon', price=50_000)
        self.comment2 = Book.objects.create(title='Sariq devni minib', author='Xudoberdi Toxtaboyev', price=70_000)
        self.comment3 = Book.objects.create(title='Shum bola', author='Gofur Gulom', price=80_000)

    def test_is_not_authenticated(self):
        url = reverse('Book-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_get_all_books(self):
        self.client.force_login(self.user)

        url = reverse('Book-list')
        response = self.client.get(url)
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)

    
    def test_get_one_book(self):
        self.client.force_login(self.user)

        url = reverse('Book-detail', kwargs={'pk': self.book.id})
        response = self.client.get(url)
        serializer = BookSerializer(self.book)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)

    def test_filter_backends(self):
        url = reverse('coment-list')
        self.client.force_login(self.user)
        response = self.client.get(url, data={'book': 'Sariq devni minib'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        seralizer = CommentSerializer([self.course1, self.course3], many=True)

        self.assertEqual(response.json(), seralizer.data)

    def test_get_search(self):
        url = reverse('comment-list')

        self.client.force_login(self.user)
        response = self.client.get(url, data={'search': 'python'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        serializer = CommentSerializer([self.comment2, self.comment3], many=True)
        self.assertEqual(response.json(), serializer.data)

    def test_get_ordering(self):
        url = reverse('comment-list')

        self.client.force_login(self.user)
        response = self.client.get(url, data={'ordering': 'name'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        serializer = CommentSerializer([self.comment2, self.comment3, self.comment1], many=True)
        self.assertEqual(response.json(), serializer.data)