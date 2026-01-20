from django.db import models

# Create your models here.

class BaseModel(models.Model):
    name = models.CharField(max_length=100)
    age=models.IntegerField()
    Join_date=models.DateField()

    class Meta:
        abstract = True

class Student(BaseModel):
    fees=models.IntegerField()
    Join_date=None

class Teacher(BaseModel):
    salary=models.IntegerField()
  

class Contractor(BaseModel):
    payment=models.IntegerField()
    Join_date=models.DateTimeField()


class ExamCenter(models.Model):
    center_name=models.CharField(max_length=100)
    center_city=models.CharField(max_length=100)

class Candidate(ExamCenter):
    name=models.CharField(max_length=100)
    roll_number=models.IntegerField()


class Product(models.Model):
    product_name=models.CharField(max_length=100)
    product_price=models.IntegerField()
    stock=models.IntegerField(default=0)

class DiscountedProduct(Product):
    class Meta:
        proxy=True
        ordering=['id'] 