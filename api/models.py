from django.db import models

# Create your models here.
#create company model third step after setting up project and app
class Company(models.Model):
    company_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    about=models.TextField()    
    type=models.CharField(max_length=50 , choices=[('IT','IT'),('Finance','Finance'),('Health','Health')])
    added_date = models.DateTimeField(auto_now_add=True)    
    active = models.BooleanField(default=True) 


def __str__(self):
        return self.name

class Employee(models.Model):
    employee_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    hire_date = models.DateField()
    job_title = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)


    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='employees')
    
    

