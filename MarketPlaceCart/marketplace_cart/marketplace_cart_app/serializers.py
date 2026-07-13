from rest_framework import serializers
from .models import Cart, CartItem


class CartSerializers(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = ['id']


class CartItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'
