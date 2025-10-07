from django.db import models
from datetime import *


# Create your models here.
class BOOKs(models.Model):
    Title = models.CharField(max_length=100)
    Author = models.CharField(max_length=100)
    Published_year = models.DateField()
    Price = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.Title},{self.Author}"
    

# class Student(models.Model):
#     name = models.CharField(max_length=30)
#     roll_num = models.PositiveIntegerField(max_length=50)
#     age = models.PositiveIntegerField()
#     grade = models.CharField(max_length=1)


#     def __str__(self):
#         return f"{self.name},{self.roll_num}"
    

class course(models.Model):
    stud_name = models.CharField(max_length=20)
    date_of_join = models.DateField(max_length=30)
    fees = models.PositiveIntegerField()
    course_name = models.CharField()

    def __str__(self):
        return f"{self.stud_name},{self.course_name}"


    