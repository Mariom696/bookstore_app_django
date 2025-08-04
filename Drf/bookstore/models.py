from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.CharField(max_length=100)
    date_of_birth = models.DateField()

class Book(models.Model):
    status_choises =[
        ('Available', 'Available'),
        ('Borrowed', 'Borrowed'),
        ('Reserved','Reserved')
    ]

    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    description = models.TextField()
    published_at = models.DateField()
    status = models.CharField(choices=status_choises, max_length=100)
    created_at = models.DateField(auto_now_add=True)
    upated_at = models.DateField(auto_now=True)
