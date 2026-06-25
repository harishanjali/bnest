from rest_framework import serializers
from .models import CustomUsers


class UserSerialiser(serializers.ModelSerializer):
    class Meta:
        model = CustomUsers
        fields = ['username','password','email','role','phone_number']
