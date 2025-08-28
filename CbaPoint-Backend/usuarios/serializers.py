from rest_framework import serializers
from .models import Usuario
from django.contrib.auth.hashers import make_password  # Para encriptar la contraseña

class UsuarioSerializer(serializers.ModelSerializer):
    confirmar_contraseña = serializers.CharField(write_only=True)

    class Meta:
        model = Usuario
        fields = ['id', 'nombres', 'apellidos', 'rol', 'tipo_documento', 'numero_documento', 'correo', 'contraseña', 'confirmar_contraseña']
    
    def validate(self, data):
        # Validar que la contraseña y la confirmación de la contraseña coincidan
        if data['contraseña'] != data['confirmar_contraseña']:
            raise serializers.ValidationError({"confirmar_contraseña": "Las contraseñas no coinciden."})
        return data

    def create(self, validated_data):
        # Eliminar 'confirmar_contraseña' antes de guardar el usuario
        validated_data.pop('confirmar_contraseña')
        # Encriptar la contraseña antes de guardarla
        validated_data['contraseña'] = make_password(validated_data['contraseña'])
        return super().create(validated_data)

    def update(self, instance, validated_data):
        # Eliminar 'confirmar_contraseña' antes de guardar
        validated_data.pop('confirmar_contraseña', None)
        # Encriptar la contraseña antes de guardarla si se actualiza
        if 'contraseña' in validated_data:
            validated_data['contraseña'] = make_password(validated_data['contraseña'])
        return super().update(instance, validated_data)
