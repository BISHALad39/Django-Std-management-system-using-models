from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    student_class = models.CharField(max_length=20)
    photo = models.ImageField(upload_to='students/', blank=True, null=True) 
