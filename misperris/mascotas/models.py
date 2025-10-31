from django.db import models
from django.contrib.auth.hashers import make_password

# Create your models here.

class Mascota(models.Model):
    nombre = models.CharField(max_length=100)
    raza = models.CharField(max_length=100)
    descripcion = models.TextField()
    foto = models.ImageField(upload_to='mascotas/')
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        verbose_name = "Mascota"
        verbose_name_plural = "Mascotas"

class UsuarioRegistrado(models.Model):
    nombres = models.CharField(max_length=100, verbose_name="Nombres")
    apellidos = models.CharField(max_length=100, verbose_name="Apellidos")
    correo = models.EmailField(unique=True, verbose_name="Correo Electrónico")
    usuario = models.CharField(max_length=50, unique=True, verbose_name="Nombre de Usuario")
    contraseña = models.CharField(max_length=128, verbose_name="Contraseña")
    telefono = models.CharField(max_length=15, verbose_name="Teléfono")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    activo = models.BooleanField(default=True, verbose_name="Usuario Activo")
    
    def save(self, *args, **kwargs):
        # Encriptar la contraseña antes de guardar
        if self.contraseña and not self.contraseña.startswith('pbkdf2_'):
            self.contraseña = make_password(self.contraseña)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.nombres} {self.apellidos} ({self.usuario})"
    
    class Meta:
        verbose_name = "Usuario Registrado"
        verbose_name_plural = "Usuarios Registrados"
        ordering = ['-fecha_registro']