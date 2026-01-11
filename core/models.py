from django.db import models

class user_details(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    email =models.EmailField(max_length=40)

    def __str__(self):
        return self.name