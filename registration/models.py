from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=150)
    age=models.IntegerField()
    email=models.EmailField(max_length=100,unique=True)
    city=models.CharField(max_length=100)
    course=models.CharField(max_length=100)
    fee=models.DecimalField(max_digits=8,decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


# Create your models here.






