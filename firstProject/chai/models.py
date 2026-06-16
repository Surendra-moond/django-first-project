from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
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
    

# one to many relation in models like a chai can have many reviews
class chaiReview(models.Model):
        chai = models.ForeignKey(mymodel,on_delete = models.CASCADE,related_name ='Reviews' )
        user = models.ForeignKey(User,on_delete = models.CASCADE)
        rating = models.IntegerField()
        comment = models.TextField()
        date_added = models.DateTimeField(default = timezone.now)
        
        def __str__(self):
           return f'{self.user.username} review for {self.chai.name}'
        
# many to many relation in models like many stores can have many chais
class Stores(models.Model):
     name = models.CharField(max_length =100)
     location = models.CharField(max_length = 100) 
     chai_varities = models.ManyToManyField(mymodel, related_name = 'stores')       

     def __str__(self):
        return self.name
     
 #one to one relation in models  like one chai can have one certificates
class Certificate(models.Model):
     chai = models.OneToOneField(mymodel, on_delete = models.CASCADE, related_name = 'certificate')
     Certificate_no = models.CharField(max_length = 100)
     issued_date = models.DateTimeField(default = timezone.now)
     Till_valid = models.DateTimeField(null=True, blank=True)

     def __str__(self):
        return f'this certificate is for {self.chai.name}'