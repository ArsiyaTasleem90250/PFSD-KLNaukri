from django.db import models

class JobSeekerProfile(models.Model):
    name=models.CharField(max_length=100)
    qualification=models.CharField(max_length=100)
    hobbies=models.CharField(max_length=100)
    skills=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    profile_photo=models.ImageField(upload_to='profilephotos/')
    def __str__(self):
        return self.name
