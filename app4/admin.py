from django.contrib import admin
from .models import Log, User, Item, Order, Pay

# Register your models here.
admin.site.register(User)
admin.site.register(Item)
admin.site.register(Order)
admin.site.register(Pay)
admin.site.register(Log)