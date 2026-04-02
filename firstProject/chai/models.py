from django.db import models
from django.utils import timezone
# Create your models here.
class mymodel(models.Model):
    CHAI_BY_CHOICES = [
        ('ML','MASALA'),
        ('GG','JAGERY'),
        ('SC','SIMPLE')
    ]
    name = models.CharField(max_length = 100)
    image = models.ImageField(upload_to = 'chais/')
    date_added = models.DateTimeField(default=timezone.now)
    type = models.CharField(max_length =2, choices = CHAI_BY_CHOICES)
    feedback = models.TextField(default ='')

    def __str__(self):
        return self.name