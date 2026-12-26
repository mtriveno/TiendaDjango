from django.contrib import admin
from .models import Contacto #la clase creada

# Register your models here.
@admin.register(Contacto)#permite visualizar contactos
class ContactoAdmin(admin.ModelAdmin):
    list_display = ("nombre","correo","telefono","asunto","creado_en")
    search_fields = ("nombre","correo","asunto")

