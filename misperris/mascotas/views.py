from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import IntegrityError, models
from django.contrib.auth.hashers import check_password
from .models import Mascota, UsuarioRegistrado
import re


# ==================== VISTAS PRINCIPALES ====================

def index(request):
    """Vista para la página principasl - muestra mascotas destacadas"""
    mascotas_destacadas = Mascota.objects.all()[:4]
    context = {
        'mascotas_destacadas': mascotas_destacadas
    }
    return render(request, 'mascotas/index2.html', context)


def galeria(request):
    """Vista que muestra todas las mascotas registradas en la galería"""
    mascotas = Mascota.objects.all()
    context = {
        'mascotas': mascotas
    }
    return render(request, 'mascotas/galeria.html', context)


def quienes_somos(request):
    """Vista para la página Quienes Somos - información de la ONG"""
    return render(request, 'mascotas/quienes_somos.html')


# ==================== SISTEMA DE REGISTRO ====================

def formulario(request):
    """Vista para el formulario de registro de nuevos usuarios"""
    if request.method == 'POST':
        # Obtener y limpiar datos del formulario
        nombres = request.POST.get('nombres', '').strip()
        apellidos = request.POST.get('apellidos', '').strip()
        correo = request.POST.get('correo', '').strip()
        usuario = request.POST.get('usuario', '').strip()
        contraseña = request.POST.get('contraseña', '').strip()
        telefono = request.POST.get('telefono', '').strip()
        
        # Validar datos
        errores = validar_datos_registro(nombres, apellidos, correo, usuario, contraseña, telefono)
        
        if errores:
            for error in errores:
                messages.error(request, error)
            return render(request, 'mascotas/formulario.html', {
                'nombres': nombres,
                'apellidos': apellidos,
                'correo': correo,
                'usuario': usuario,
                'telefono': telefono
            })
        
        # Intentar crear el usuario
        try:
            nuevo_usuario = UsuarioRegistrado(
                nombres=nombres,
                apellidos=apellidos,
                correo=correo,
                usuario=usuario,
                contraseña=contraseña,
                telefono=telefono
            )
            nuevo_usuario.save()
            
            messages.success(
                request, 
                f'¡Registro exitoso! Bienvenido/a {nombres}, tu cuenta ha sido creada correctamente.'
            )
            return redirect('mascotas:formulario')
            
        except IntegrityError as e:
            manejar_error_integridad(request, e)
            return render(request, 'mascotas/formulario.html', {
                'nombres': nombres,
                'apellidos': apellidos,
                'correo': correo,
                'usuario': usuario,
                'telefono': telefono
            })
        
        except Exception as e:
            messages.error(request, 'Ocurrió un error inesperado. Por favor, inténtelo de nuevo.')
            return render(request, 'mascotas/formulario.html', {
                'nombres': nombres,
                'apellidos': apellidos,
                'correo': correo,
                'usuario': usuario,
                'telefono': telefono
            })
    
    return render(request, 'mascotas/formulario.html')


# ==================== SISTEMA DE LOGIN ====================

def login(request):
    """Vista para el login de usuarios registrados"""
    if request.method == 'POST':
        usuario_input = request.POST.get('usuario', '').strip()
        contraseña_input = request.POST.get('contraseña', '').strip()
        recordar = request.POST.get('recordar')
        
        # Validaciones básicas
        if not usuario_input or not contraseña_input:
            messages.error(request, 'Por favor, complete todos los campos.')
            return render(request, 'mascotas/login.html', {'usuario': usuario_input})
        
        try:
            # Buscar usuario por nombre de usuario o correo
            usuario_obj = UsuarioRegistrado.objects.filter(
                models.Q(usuario=usuario_input) | models.Q(correo=usuario_input)
            ).first()
            
            if usuario_obj and usuario_obj.activo:
                # Verificar contraseña
                if check_password(contraseña_input, usuario_obj.contraseña):
                    messages.success(request, f'¡Bienvenido/a {usuario_obj.nombres}!')
                    
                    # Configurar sesión (opcional)
                    # request.session['usuario_id'] = usuario_obj.id
                    # request.session['usuario_nombre'] = usuario_obj.nombres
                    
                    return redirect('mascotas:index')
                else:
                    messages.error(request, 'Contraseña incorrecta.')
            else:
                if usuario_obj and not usuario_obj.activo:
                    messages.error(request, 'Tu cuenta está desactivada. Contacta al administrador.')
                else:
                    messages.error(request, 'Usuario no encontrado.')
            
        except Exception as e:
            messages.error(request, 'Error al procesar el login. Inténtalo de nuevo.')
        
        return render(request, 'mascotas/login.html', {'usuario': usuario_input})
    
    return render(request, 'mascotas/login.html')


# ==================== VISTAS DE PRUEBA/DESARROLLO ====================

def bienvenida(request):
    """Vista de prueba para mostrar mensaje de bienvenida"""
    # Simulación de usuario autenticado
    user = {
        'autenticación': True,
        'username': 'Inacapito'
    }
    
    context = {'user': user}
    return render(request, 'mascotas/bienvenida.html', context)


def mostrar_frutas(request):
    """Vista de prueba para mostrar una lista de frutas"""
    frutas = [
        {'nombre': 'Manzana', 'color': 'Rojo'},
        {'nombre': 'Banana', 'color': 'Amarillo'},
        {'nombre': 'Uva', 'color': 'Morado'}
    ]
    
    context = {'frutas': frutas}
    return render(request, 'mascotas/lista_frutas.html', context)


# ==================== FUNCIONES AUXILIARES ====================

def validar_datos_registro(nombres, apellidos, correo, usuario, contraseña, telefono):
    """Valida los datos del formulario de registro y retorna una lista de errores"""
    errores = []
    
    # Validar campos obligatorios
    if not nombres:
        errores.append("El campo Nombres es obligatorio.")
    if not apellidos:
        errores.append("El campo Apellidos es obligatorio.")
    if not correo:
        errores.append("El campo Correo es obligatorio.")
    if not usuario:
        errores.append("El campo Usuario es obligatorio.")
    if not contraseña:
        errores.append("El campo Contraseña es obligatorio.")
    if not telefono:
        errores.append("El campo Teléfono es obligatorio.")
    
    # Validar formato de email
    if correo and not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', correo):
        errores.append("El formato del correo electrónico no es válido.")
    
    # Validar longitud de contraseña
    if contraseña and len(contraseña) < 6:
        errores.append("La contraseña debe tener al menos 6 caracteres.")
    
    # Validar longitud de usuario
    if usuario and len(usuario) < 3:
        errores.append("El nombre de usuario debe tener al menos 3 caracteres.")
    
    return errores


def manejar_error_integridad(request, error):
    """Maneja errores de integridad en la base de datos"""
    error_str = str(error)
    if 'correo' in error_str:
        messages.error(request, 'Este correo electrónico ya está registrado.')
    elif 'usuario' in error_str:
        messages.error(request, 'Este nombre de usuario ya está en uso.')
    else:
        messages.error(request, 'Error al registrar usuario. Por favor, inténtelo de nuevo.')