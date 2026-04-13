from django.db import models

class AQIRecord(models.Model):
    date    = models.DateField()
    city    = models.CharField(max_length=100)
    area    = models.CharField(max_length=100)
    pm25    = models.FloatField()
    pm10    = models.FloatField()
    no2     = models.FloatField()
    so2     = models.FloatField()
    aqi     = models.IntegerField()
    source  = models.CharField(max_length=100)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.date} | {self.area} | AQI {self.aqi}"
