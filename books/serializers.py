from rest_framework import serializers
from .models import Book
from django.contrib.auth.models import User

class BookSerializer(serializers.HyperlinkedModelSerializer):
    admin_username = serializers.ReadOnlyField(source='admin_username.username')
    class Meta:
        model = Book
        fields = ['id','url','title','author','category','admin_username','publication_date','date_added']

class UserSerializer(serializers.HyperlinkedModelSerializer):
    books = BookSerializer(many=True, read_only=True)
    class Meta:
        model = User
        fields = ['id', 'url', 'username', 'books']