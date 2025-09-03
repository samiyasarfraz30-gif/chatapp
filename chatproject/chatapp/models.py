from django.db import models
from django.contrib.auth.models import User

# instagram Example:
# username = samiya(unique=True) id  5005
# del samiya
# create new account with same username
# samiay id = 6000


# Create your models here.
class Room(models.Model):
    name = models.CharField(max_length=100, unique=True) #unique=True means same room name not add again
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE) #It means we link the User table to room
    #on_delete=models.CASCADE It means that the cascade delete all the chat and room chat of the user and cannot access it
    def __str__(self):
        return self.name
    
class Message(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE) #If room deleted all the message of that room will be deleted
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True) #It will automatically add the time when message is created
    
#METHOD 1 : To add any  new field    
# from django.contrib.auth.models import AbstractUser    
# class CustomUser(AbstractUser):
#     phone_number =  models.TextField() and also add chatapp.CustomUser in settings.py

#METHOD 2:
class CustomUser(models.Model): #To add any new field in user table 
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    phone_number = models.TextField()
