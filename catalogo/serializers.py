from rest_framework import serializers
from .models import Libro

class LibroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Libro
        fields = ['id', 'titulo', 'autor', 'anio', 'isbn', 'creado']
        read_only_fields = ['id', 'creado']

    def validate_anio(self, value):
        if value < 1400 or value > 2100:
            raise serializers.ValidationError("Año fuera de rango.")
        return value