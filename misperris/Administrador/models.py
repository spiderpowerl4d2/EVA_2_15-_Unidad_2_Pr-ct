from django.db import models

# Create your models here.
from django.db import models
from mascotas.models import Mascota


class Cliente(models.Model):
    """Modelo para almacenar información de clientes"""
    run_cliente = models.CharField(max_length=10, unique=True, verbose_name="RUN Cliente")
    nombre_cliente = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    correo = models.TextField(verbose_name="Correo Electrónico")
    telefono = models.CharField(max_length=12, verbose_name="Teléfono")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    
    def __str__(self):
        return f"{self.nombre_cliente} {self.apellido} - {self.run_cliente}"
    
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ['-fecha_registro']


class Solicitud(models.Model):
    """Modelo para gestionar solicitudes de adopción o información de mascotas"""
    # No es necesario definir 'id' explícitamente, Django lo crea automáticamente
    run_cliente = models.ForeignKey(
        Cliente, 
        on_delete=models.CASCADE, 
        verbose_name="Cliente",
        related_name="solicitudes"
    )
    nombre_mascota = models.ForeignKey(
        Mascota, 
        on_delete=models.CASCADE, 
        verbose_name="Mascota",
        related_name="solicitudes"
    )
    detalle = models.TextField(verbose_name="Detalle de la Solicitud")
    fecha = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Solicitud")
    
    # Campos adicionales útiles
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('en_proceso', 'En Proceso'),
        ('aprobada', 'Aprobada'),
        ('rechazada', 'Rechazada'),
    ]
    estado = models.CharField(
        max_length=20, 
        choices=ESTADO_CHOICES, 
        default='pendiente',
        verbose_name="Estado"
    )
    
    def __str__(self):
        return f"Solicitud #{self.id} - {self.run_cliente.nombre_cliente} - {self.nombre_mascota.nombre}"
    
    class Meta:
        verbose_name = "Solicitud"
        verbose_name_plural = "Solicitudes"
        ordering = ['-fecha']