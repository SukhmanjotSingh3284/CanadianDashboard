from django.db import models

class PopulationRecord(models.Model):
    province = models.CharField(max_length=100)
    year = models.IntegerField()
    population = models.IntegerField()

    def __str__(self):
        return f"{self.province} - {self.year}"