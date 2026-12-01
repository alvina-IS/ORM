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