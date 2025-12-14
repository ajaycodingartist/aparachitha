from rest_framework import serializers
from .models import CustomUser, Categorys, Transactions

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):
        user = CustomUser(
            username=validated_data['username'],
            email=validated_data['email']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorys
        fields = ['id', 'name', 'type', 'user']
        read_only_fields = ['user']

class TransactionSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    type = serializers.CharField(source='category.type', read_only=True)

    class Meta:
        model = Transactions
        fields = [
            'id',
            'category',
            'category_name',
            'type',
            'amount',
            'date',
            'notes',
            'user'
        ]
        read_only_fields = ['user']
