from django.db import models

# Create your models here.
class Profile(models.Model):
    def __str__(self):
        return self.name
    name = models.CharField(max_length=2000)
    email = models.CharField(max_length=2000)
    phone_no = models.CharField(max_length=15)
    summary = models.TextField(max_length=2000)
    relationships = models.CharField(max_length=2000)
    chosen_salary = models.IntegerField()
    rank = models.CharField(max_length=2000)
    degree = models.CharField(max_length=2000)
    school = models.CharField(max_length=2000)
    university = models.CharField(max_length=2000)
    previous_work = models.TextField(max_length=2000)
    skills = models.TextField(max_length=2000)