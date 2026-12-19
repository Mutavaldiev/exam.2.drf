from django.db import models

# Create your models here.


from django.contrib.auth.models import User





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
    start_date  = models.DateTimeField(auto_now_add="now")
    end_date  = models.DateTimeField(auto_now_add="now")
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices= STATUS_CHOISE, default="before")
    ticket_price = models.DecimalField(max_digits=5, decimal_places=2)
    total_ticket = models.PositiveIntegerField()





class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    tickets = models.PositiveIntegerField()
    total_price = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add="now")
    is_active = models.BooleanField(default=True)




class User(models.Model):
    email = models.CharField(max_length=50)
    