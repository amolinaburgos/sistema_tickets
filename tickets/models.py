from django.db import models
from django.contrib.auth.models import User

class Equipo(models.Model):
    TIPO_CHOICES = [
        ('laptop', 'Laptop'),
        ('desktop', 'Desktop'),
        ('router', 'Router'),
        ('servidor', 'Servidor'),
        ('impresora', 'Impresora'),

        ('otro', 'Otro'),
    ]

    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    modelo = models.CharField(max_length=100)
    serie = models.CharField(max_length=100, unique=True)
    procesador = models.CharField(max_length=100, blank=True)
    ram = models.CharField(max_length=50, blank=True)
    asignado_a = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='equipos')

    def __str__(self):
        return f"{self.nombre} - S/N: {self.serie}"

class Ticket(models.Model):
    STATUS_CHOICES = [
        ('abierto', 'Abierto'),
        ('proceso', 'En Proceso'),
        ('cerrado', 'Cerrado'),
    ]
    
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    estado = models.CharField(max_length=20, choices=STATUS_CHOICES, default='abierto')
    creado_por = models.ForeignKey(User, on_delete=models.CASCADE)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    # Relación con el equipo afectado
    equipo = models.ForeignKey(Equipo, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets')

    # Campo para el técnico que atiende/finaliza
    tecnico = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets_asignados')
    estado = models.CharField(max_length=20, choices=[('Abierto', 'Abierto'), ('Finalizado', 'Finalizado')], default='Abierto')
    fecha_finalizacion = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"#{self.id} - {self.titulo} ({self.estado})"

class Comentario(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name='comentarios')
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    texto = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comentario de {self.autor} en Ticket #{self.ticket.id}"
