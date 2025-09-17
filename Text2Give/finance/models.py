from django.contrib.auth.models import AbstractUser
from django.db import models
import datetime

class Donor(AbstractUser):
    phonenumber = models.CharField(max_length=25, blank=True, null=True)



class Campaign(models.Model):
    name = models.CharField(max_length=25, verbose_name="Campaign Name", help_text="Enter the campaign's name.")
    description = models.CharField(max_length=500, verbose_name="Description", help_text="Enter the campaign's description.")
    goal_amount = models.IntegerField(null=False, blank=False, default=0, verbose_name="Goal Amount", help_text="Enter the goal amount for the campaign.")
    start_date = models.DateField()
    end_date = models.DateField(default=datetime.date.today) 

    

class Donation(models.Model):
    campaign = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    message = models.TextField()

    def __str__(self):
        return f"Donation of {self.amount} to {self.campaign}"
    
class Payment(models.Model):
    mobile = models.CharField(max_length=255)
    bank = models.CharField(max_length=255)
    message = models.TextField()

    def __str__(self):
        return f"Payment from {self.mobile} through {self.bank}"




# class Organization(models.Model):
#     ID = models.AutoField(primary_key=True)
#     NAME =models.CharField(max_length =25)
#     ADDRESS =models.CharField(max_length =25)
#     donorID = models.ForeignKey (Donor, on_delete = models.CASCADE)



# class paymentMethod(models.Model):
#     id = models.AutoField(primary_key=True)
#     method = models.CharField(max_length=25)


# class Textmessage(models.Model):
#     MesID = models.AutoField(primary_key=True)
#     Timestamp =models.DateTimeField(auto_now_add=True)
#     Context =models.CharField(max_length =25)
#     CamID = models.ForeignKey (Campaign, on_delete = models.CASCADE)


# class Transaction(models.Model):
#     transid = models.AutoField(primary_key=True)
#     amount =  models.IntegerField( null=False, blank= False, default=0)
#     create_date = models.DateTimeField(auto_now_add=True)
#     status = models.CharField (max_length = 25)
#     donorID = models.ForeignKey(Donor, on_delete = models.CASCADE)
#     id= models.ForeignKey(paymentMethod, on_delete = models.CASCADE) 






   
    
    

        