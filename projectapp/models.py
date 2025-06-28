from enum import unique

from django.db import models

# Create your models here.
class department(models.Model):
    dep_name=models.CharField(max_length=60,unique=True)

class Student(models.Model):
    name = models.CharField(max_length=50)
    marks = models.IntegerField()
    dep = models.ForeignKey(department, to_field='dep_name', on_delete=models.CASCADE)

class author(models.Model):
    aut_name=models.CharField(max_length=50,unique=True)
    def __str__(self):
        return self.aut_name

class book(models.Model):
    book_name=models.CharField(max_length=50)
    price=models.IntegerField()
    Book_author=models.ForeignKey(author, to_field='aut_name', on_delete=models.CASCADE)

    def __str__(self):
        return self.Book_author


class Details(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    location = models.CharField(max_length=100)
    ph_no = models.BigIntegerField()

    def __str__(self):
        return self.name

class Employee(models.Model):
    name=models.CharField(max_length=50)
    dep=models.CharField(max_length=50)
    role=models.CharField(max_length=50)
    sal=models.BigIntegerField()

    def __str__(self):
        return self.name

