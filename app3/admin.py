from django.contrib import admin
from .models import Product, Stock, Price, Review,Ship

# Register your models here.
admin.site.register(Product)
admin.site.register(Stock)
admin.site.register(Price)
admin.site.register(Review)
admin.site.register(Ship)