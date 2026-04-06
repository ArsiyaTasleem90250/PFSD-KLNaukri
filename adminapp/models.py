from django.db import models

# Create your models here.
class useraccount(models.Model):
        ROLE_CHOICES = [
            ('employer','Employer'),
            ('jobseeker','Job Seeker'),
        ]
        first_name = models.CharField(max_length=100)
        last_name = models.CharField(max_length=50)
        email = models.EmailField(primary_key=True)
        phonenumber=models.CharField(max_length=20)
        role=models.CharField(max_length=10,choices=ROLE_CHOICES)
        def __str__(self):
            return self.firstname