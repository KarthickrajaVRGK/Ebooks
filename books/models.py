from django.db import models

class Category(models.Model):
     name = models.CharField(max_length=100, unique=True)
     description = models.TextField(blank=True, null=True)



class Book(models.Model):
    title=models.CharField(max_length=100)
    cover= models.ImageField(upload_to='images/', null=True, blank=True)
    document=models.FileField(upload_to='documents/',null=True,blank=True)
    author=models.CharField(max_length=30)
    description=models.TextField()
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='books')

    
