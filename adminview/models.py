from django.db import models
from simple_history.models import HistoricalRecords
from django.utils import timezone

# Create your models here.
class manualepcinventory(models.Model):
    hostname = models.CharField(max_length=300, unique=True)
    domainname = models.CharField(max_length=300)
    user = models.CharField(max_length=300)
    os = models.CharField(max_length=300)
    osversion = models.CharField(max_length=300)
    computertype = models.CharField(max_length=300)
    manufacter= models.CharField(max_length=300)
    devicemodel= models.CharField(max_length=300)
    serialnumber= models.CharField(max_length=300)
    productid= models.CharField(max_length=300)
    ipaddress = models.CharField(max_length=300)
    
    #campos a ignorar
    ticket = models.CharField(max_length=100, blank=True, null=True)
    linkTicket = models.URLField(max_length=200, blank=True, null=True)
    responsiva = models.FileField(upload_to='computerResponsives/', blank=True, null=True)
    imgequipo  = models.ImageField(upload_to='imgequipos/', blank=True, null=True)
    imgequipo2  = models.ImageField(upload_to='imgequipos/', blank=True, null=True)
    firma = models.ImageField(upload_to='firmas/', blank=True, null=True)
    history = HistoricalRecords()

        


    def __str__(self):
        return self.hostname
