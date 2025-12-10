from django.db import models
from datetime import timedelta, date

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    seat_number = models.IntegerField()
    fee = models.DecimalField(max_digits=10, decimal_places=2)
    joining_date = models.DateField()
    is_fee_paid = models.BooleanField(default=False)
    renewal_date = models.DateField(null=True, blank=True)

    def is_payment_due(self):
        due_date = self.joining_date + timedelta(days=30)
        return date.today() >= due_date and not self.is_fee_paid
    
    def __str__(self):
        return f"{self.name} - Seat {self.seat_number}"