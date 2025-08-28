from django.db import models

class Usuario(models.Model):
    ROL_CHOICES = [
        ('Aprendiz', 'Aprendices'),
        ('Instructor', 'Instructores'),
        ('Administrativo', 'Administrativos'),
    ]
    
    TIPO_DOCUMENTO_CHOICES = [
        ('CC', 'Cédula de Ciudadanía'),
        ('TI', 'Tarjeta de Identidad'),
        ('CE', 'Cédula de Extranjería'),
        ('Otro', 'Otros'),
    ]
    
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    rol = models.CharField(max_length=20, choices=ROL_CHOICES)
    tipo_documento = models.CharField(max_length=20, choices=TIPO_DOCUMENTO_CHOICES)
    numero_documento = models.CharField(max_length=20, unique=True)
    correo = models.EmailField(unique=True)
    contraseña = models.CharField(max_length=255)  # Asegúrate de usar un buen hashing para la contraseña
    
    def __str__(self):
        return f"{self.nombres} {self.apellidos}"
