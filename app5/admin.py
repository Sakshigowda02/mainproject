from django.contrib import admin
from .models import App, Bill, Doc, Pat, Ward

# Register your models here.
admin.site.register(Pat)
admin.site.register(Doc)
admin.site.register(App)
admin.site.register(Bill)
admin.site.register(Ward)