from django.db import models
from django.utils import timezone

class Author(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()

    def __str__(self):
            return self.name

class Tag(models.Model):
    name = models.CharField(max_length=70)

    def __str__(self):
        return self.name


class Blog(models.Model):
    Blog_title = models.CharField(max_length=225)
    image = models.ImageField(upload_to='post', blank=True, null=True)
    Author = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(default=timezone.now, editable=False)
    

    def __str__(self):
        return self.Blog_title


     
class Blogdtl(models.Model):
     title = models.CharField()
     content = models.CharField()
     created_at = models.DateTimeField(auto_now_add=True)
     updated_at = models.DateTimeField(auto_now=True)

     def __str__(self):
             return self.title
     




# Create your models here.
