from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser





class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username


class Category(models.Model):
    name = models.CharField(max_length=50)



class Event(models.Model):
    STATUS_CHOISE = [
        ("complete","COMPLETE"),
        ("going","GOING"),
        ("before","BEFORE"),
    ]
    
    name = models.CharField(max_length=50)
    caption = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    address = models.CharField(max_length=50)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices= STATUS_CHOISE, default="before")
    is_published = models.BooleanField(default=True)
    ticket_price = models.DecimalField(max_digits=7, decimal_places=2)
    total_ticket = models.PositiveIntegerField()





class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    tickets = models.PositiveIntegerField()
    total_price = models.PositiveIntegerField()
    status = models.CharField(max_length=20,default="booked")
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)