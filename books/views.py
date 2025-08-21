from django.shortcuts import render
from rest_framework import viewsets
from rest_framework import permissions
from .models import Book
from .permissions import IsOwnerOrReadOnly
from .serializers import BookSerializer, UserSerializer
from django.contrib.auth.models import User
# Create your views here.

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly,IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(admin_username=self.request.user)

class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer