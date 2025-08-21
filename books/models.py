from tkinter.constants import CASCADE

from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=250,default='Золотая рыбка')
    author = models.CharField(max_length=250,default='А.С. Пушкин')
    category = models.CharField(max_length=100,default='Сказки')
    publication_date = models.DateField(default='00.00.0000')
    date_added = models.DateTimeField(auto_now_add=True)
    admin_username = models.ForeignKey('auth.User',related_name='books',on_delete=models.CASCADE)

    class Meta:
        ordering = ['date_added']
