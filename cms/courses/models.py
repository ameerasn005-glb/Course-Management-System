from django.db import models

# Create your models here.
# from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=200)
    duration = models.CharField(max_length=100)
    fees = models.DecimalField(max_digits=10, decimal_places=2)
    trainer = models.CharField(max_length=200)
    description = models.TextField()
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
