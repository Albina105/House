from rest_framework import serializers
from .models import User, Region, City, Property, PropertyImage, Review, District


class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ['id', 'name']


class CitySerializer(serializers.ModelSerializer):
    region = RegionSerializer(read_only=True)

    class Meta:
        model = City
        fields = ['id', 'name', 'region']


class DistrictSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)

    class Meta:
        model = District
        fields = ['id', 'name', 'city']


class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email', 'phone_number', 'role']


class UserDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class UserReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['id', 'image']


class ReviewSerializer(serializers.ModelSerializer):
    author = UserReviewSerializer(read_only=True)
    seller = UserReviewSerializer(read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'author', 'seller', 'stars', 'rating', 'comment', 'created_at']


class PropertySerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)
    reviews_received = ReviewSerializer(many=True, read_only=True, source='seller.reviews_received')
    region = RegionSerializer(read_only=True)
    city = CitySerializer(read_only=True)
    district = DistrictSerializer(read_only=True)
    seller = UserListSerializer(read_only=True)

    class Meta:
        model = Property
        fields = [
            'id',
            'seller',
            'title',
            'description',
            'property_type',
            'region',
            'city',
            'district',
            'address',
            'price',
            'area',
            'rooms',
            'floor',
            'total_floors',
            'documents',
            'created_at',
            'images',
            'reviews_received'
        ]




