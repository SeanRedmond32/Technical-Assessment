import uuid
from django.db import models
from django.urls import reverse

# Create your models here.
class Country(models.Model):
    id = models.UUIDField(primary_key=True,
        default=uuid.uuid4,
        editable=False)
    name = models.CharField(max_length=50)
    description = models.TextField()
    continent = models.CharField(max_length=50)

    def __str__(self):
        return self.name