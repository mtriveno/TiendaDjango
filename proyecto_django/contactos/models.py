from django.db import models

# Create your models here.
#definimos clases de modelo
class Contacto(models.Model):
    nombre = models.CharField(max_length=40)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20)
    asunto = models.CharField(max_length=150)
    mensaje = models.TextField()
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):#define algunos cambos que vamos a mostrar
        return f"{self.nombre} ({self.correo})" # define como tal algunos campos que queremos mostrar
    