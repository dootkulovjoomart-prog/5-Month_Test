from rest_framework import serializers
from rest_framework.exceptions import  ValidationError
from django.contrib.auth.models import User

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length = 150)
    password = serializers.CharField()

    def validate_username(self , username ):
        try:
            User.objects.get(username = username )
        except:
            return username
        raise ValidationError('Username already exixts')
    
    def create(self , validate_data):
        return User.objects.create_user(**validate_data)
    

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
