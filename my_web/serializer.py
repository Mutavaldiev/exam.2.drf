from rest_framework.serializers import Modelserializer
from .models import *
from .models import User
from rest_framework import serializer
from rest_framework import serializers
from .models import CustomUser




class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'password']
    def create(self, validated_data):
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user




class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    





    
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = "__all__"







class EventSerializer(Modelserializer):
    class Meta:
        model = Event
        fields = "__all__"





class CategorySerializer(Modelserializer):
    class Meta:
        model = Category
        fields = "__all__"




class OrderSerializer(Modelserializer):
    class Meta:
        model =Order
        fields = "__all__"
    
