from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from .models import Category, Book, Comment
from .serializers import CategorySerializer, BookSerializer, CommentSerializer ,RegisterSerializer


class CategoryViewSet(ModelViewSet):
    # queryset = Category.objects.all().select_related('books').only('name')
    queryset = Category.objects.all().prefetch_related('books').defer()

    serializer_class = CategorySerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]


class BookViewSet(ModelViewSet):
    queryset = Book.objects.all().select_related('category').only('id', 'title', 'author', 'price')
    serializer_class = BookSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = {'author', 'price', 'category'}
    search_fields = ['title', 'author', 'description']
    ordering_fields = ['price', 'categoy', 'author', 'id', 'title']



class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all().select_related('book').defer('description')
    serializer_class = BookSerializer
    authentication_classes = [TokenAuthentication]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['book', 'user', 'text']
    search_fields = [ 'text', 'book']
    ordering_fields = ['book', 'user','id']


