from django.db import models

class Tarea(models.Model):
    PRIORIDAD_CHOICES = [           # Define las opciones validas para el campo
        ('baja',  'Baja'),
        ('media', 'Media'),
        ('alta',  'Alta'),
    ]

    titulo = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    completada = models.BooleanField(default=False)
    creada_en = models.DateTimeField(auto_now_add=True)
    prioridad = models.CharField(   # Nuevo campo de prioridad
        max_length=5,
        choices=PRIORIDAD_CHOICES,
        default='media',            # La prioridad media es el valor por defecto
    )

    def __str__(self):
        return self.titulo