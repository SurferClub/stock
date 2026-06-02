from django.db import models

# Create your models here.
import uuid
import datetime
from django.utils import timezone
from django.contrib.auth import get_user_model

user = get_user_model()


class Item(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=600, null=True)
    fecha = models.DateTimeField('fecha_publicacion', default=timezone.now() )    
    user_id = models.ForeignKey(user, on_delete=models.CASCADE)
    img = models.FileField(upload_to="img/", default="inventario/bb2.jpg")


    def get_absolute_url(self):
        from django.urls import reverse_lazy
        return reverse_lazy("inventario:contador", kwargs={"pk": self.pk})
    

class Contador(models.Model):
    total = models.IntegerField()
    key = models.ForeignKey(Item, on_delete=models.CASCADE)
    
    def __str__(self):
        return str(self.total)
