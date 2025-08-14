from django.db import models

# Create your models here.

class LoginTable(models.Model):
    username=models.CharField(max_length=100, null=True, blank=True)
    password=models.CharField(max_length=100, null=True, blank=True)
    user_type=models.CharField(max_length=100, null=True, blank=True)
class UserTable(models.Model):
    name=models.CharField(max_length=100, null=True, blank=True)
    age=models.IntegerField( null=True, blank=True)
    gender=models.CharField(max_length=100, null=True, blank=True)
    address=models.CharField(max_length=100, null=True, blank=True)
    phone_no=models.CharField(max_length=100, null=True, blank=True)
    email_id=models.CharField(max_length=100, null=True, blank=True)
    login_id=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
class RepliesTable(models.Model):
    user_id=models.ForeignKey(UserTable,on_delete=models.CASCADE, null=True, blank=True)
    complaints=models.CharField(max_length=100, null=True, blank=True)
    replies=models.CharField(max_length=100, null=True, blank=True)
    date=models.DateField(max_length=100, null=True, blank=True)
class FeedbackTable(models.Model):
    user_id=models.ForeignKey(UserTable,on_delete=models.CASCADE, null=True, blank=True)
    feedback=models.CharField(max_length=100, null=True, blank=True)
    date=models.DateField(max_length=100, null=True, blank=True)
    
    
   