from django.db import models
from datetime import datetime
from django.contrib.auth.models import User
from django.db.models import Sum

class items(models.Model):  
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    name = models.CharField(max_length=500, default='none')
    location = models.CharField(max_length=500, default='none')
    date = models.DateTimeField(default=datetime(2025, 1, 1, 0, 0))


class Donation(models.Model):
    profile = models.ForeignKey("Devasmriti_App2.Profile", on_delete=models.SET_NULL, null=True, blank=True)
    item = models.ForeignKey("items", on_delete=models.CASCADE)
    donor_name = models.CharField(max_length=100)
    donor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    donate_amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    mobile_number = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    donated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.donor_name} donated {self.donate_amount} to {self.item}"

    @staticmethod
    def total_donations_for_item(item):
        return Donation.objects.filter(item=item).aggregate(total=Sum("donate_amount"))["total"] or 0