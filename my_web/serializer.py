from rest_framework.serializers import ModelSerializer
from .models import Category, CustomUser, Event, Order
from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from .models import Category, CustomUser, Event, Order



class RegisterSerializer(ModelSerializer):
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




    
class ProfileSerializer(ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']






class EventSerializer(ModelSerializer):
    class Meta:
        model = Event
        fields = "__all__"





class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"




class OrderSerializer(ModelSerializer):
    class Meta:
        model = Order
        fields = "__all__"
        read_only_fields = ['user', 'event', 'total_price']