from django.contrib import admin
from .models import CustomUser, Categorys, Transactions

# Basic registration (no customization)
admin.site.register(CustomUser)
admin.site.register(Categorys)
admin.site.register(Transactions)
