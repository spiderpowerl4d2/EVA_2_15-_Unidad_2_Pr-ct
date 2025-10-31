from django.contrib import admin
from .models import Mascota, UsuarioRegistrado

# Register your models here.

@admin.register(Mascota)
class MascotaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'raza', 'descripcion')
    list_filter = ('raza',)
    search_fields = ('nombre', 'raza')

@admin.register(UsuarioRegistrado)
class UsuarioRegistradoAdmin(admin.ModelAdmin):
    list_display = ('nombres', 'apellidos', 'usuario', 'correo', 'telefono', 'fecha_registro', 'activo')
    list_filter = ('activo', 'fecha_registro')
    search_fields = ('nombres', 'apellidos', 'usuario', 'correo')
    readonly_fields = ('fecha_registro', 'contraseña')
    list_per_page = 25
    
    fieldsets = (
        ('Información Personal', {
            'fields': ('nombres', 'apellidos', 'correo', 'telefono')
        }),
        ('Cuenta de Usuario', {
            'fields': ('usuario', 'contraseña', 'activo')
        }),
        ('Información del Sistema', {
            'fields': ('fecha_registro',),
            'classes': ('collapse',)
        }),
    )