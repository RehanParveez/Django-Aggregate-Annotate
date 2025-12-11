from django.db import models

# Create your models here.

# class Author(models.Model):
#     name = models.CharField(max_length=50)
 
#     def __str__(self):
#         return self.name

# class Book(models.Model):
#     title = models.CharField(max_length=100)
#     author = models.ForeignKey(Author, on_delete=models.CASCADE)
#     price = models.IntegerField()
#     published_date = models.DateField()

#     def __str__(self):
#         return self.title
    









class Category(models.Model):
    name = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
    
class Products(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    price = models.IntegerField()
    name = models.CharField(max_length=50)
    tags = models.ManyToManyField("Tag", related_name='products', blank=True)
        
    def __str__(self):
        return self.name         
    
class Tag(models.Model):
    name = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
    
    
    
    