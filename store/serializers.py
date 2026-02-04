from rest_framework import serializers
from .models import Product, User


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "title", "description", "price"]


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "username",
            "user_pass",
            "first_name",
            "last_name",
            "country",
            "state",
            "city",
            "postal_code",
            "address",
            "address_2",
        ]
