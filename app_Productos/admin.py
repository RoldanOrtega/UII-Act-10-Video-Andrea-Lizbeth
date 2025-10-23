from django.contrib import admin

# Register your models here.
from .models import Productos # Cambiado de Comic a Producto

admin.site.register(Productos)