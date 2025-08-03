from django.contrib import admin
from .models import FoodItem,add_to_cart
# Register your models here.
admin.site.register(FoodItem)
admin.site.register(add_to_cart)