from rest_framework import serializers

from MelanomaApp.models import *

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model= UserTable
        fields = ['name','age','gender','address','phone_no','email_id','login_id']
class LoginSerializer(serializers.ModelSerializer):
    class Meta:
        model= LoginTable
        fields = ['username','password','user_type']
class RepliesSerializer(serializers.ModelSerializer):
    class Meta:
        model= RepliesTable
        fields = ['user_id','complaints','replies','date']
class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model= FeedbackTable
        fields = ['user_id','feedback','date']
