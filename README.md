# Ex02 Django ORM Web Application
## Date: 30-11-2026

## AIM
To develop a Django Application to store and retrieve data from a Vehicle Service Database platform using Object Relational Mapping(ORM).

## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Detect changes and create migration files that describe how to modify the database schema

### STEP 5:
Execute the migration files and update the database schema to match your Django models

### STEP 6:
Create a superuser with full access rights to all models and data through the admin interface.

### STEP 7:
Apply the migration files of the created app to the database

### STEP 8:
Execute Django admin using localhost and create details for 10 entries

## PROGRAM
models.py
```
from django.db import models
from django.contrib import admin
class FoodItem(models.Model):
    item_id = models.AutoField(primary_key=True)
    dish_name = models.CharField(max_length=100)
    restaurant_name = models.CharField(max_length=100)
    cuisine_type = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    delivery_fee = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    prep_time_mins = models.IntegerField(default=20)
    rating = models.FloatField(default=4.0)

class food_admin(admin.ModelAdmin):
    list_display = ["item_id","dish_name", "restaurant_name", "cuisine_type", "price","delivery_fee","prep_time_mins","rating"]
```
admin.py
```
from django.contrib import admin
from .models import FoodItem,food_admin
admin.site.register(FoodItem,food_admin)
```


## OUTPUT

![alt text](image.png)

## RESULT
Thus the program for creating vehicle service Database using ORM hss been executed successfully.
