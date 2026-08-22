from django.db import models
from django.db.models import Sum
from django.apps import apps

# Create your models here.
class User(models.Model):
    mobile = models.CharField(max_length=10, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.mobile
    

class Details(models.Model):
    profile_image=models.ImageField(upload_to='images/', blank=True, null=True)
    profile_name= models.CharField(max_length=500, default="none")
    profile_email= models.EmailField()
    profile_gotra= models.CharField(max_length=500, default="none")


class Profile(models.Model):
    profile_name = models.CharField(max_length=150, blank=True, null=True)
    profile_email = models.EmailField(blank=True, null=True)
    profile_gotra = models.CharField(max_length=100, blank=True, null=True)
    profile_image = models.ImageField(upload_to="profile_images/", blank=True, null=True)
    profile_phone = models.CharField(max_length=15, unique=True, help_text="Unique Phone number")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.profile_name or 'No Name'} ({self.profile_phone})"

    def total_donated_amount(self):
        Donation = apps.get_model("Devasmriti_App", "Donation")  # lazy import
        return Donation.objects.filter(donor=self.profile_user).aggregate(
            total=Sum("donate_amount")
        )["total"] or 0