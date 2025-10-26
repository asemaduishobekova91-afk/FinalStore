from os import write

from .models import (UserProfile,Category,SubCategory,
                     Product,ProductImage,Review,Cart,CartItem,
                     Favorite,FavoriteItem)

from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number', 'status']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSeriaLizer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name']


class UserProfileReviewSeriaLizer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name']

class CategoryListSeriaLizer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_image', 'category_name' ]


class SubCategoryListSeriaLizer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id', 'sub_category_name']

class ProductImageSeriaLizer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['image']


class ProductListSeriaLizer(serializers.ModelSerializer):
    image = ProductImageSeriaLizer(many=True, read_only=True)
    subcategory = SubCategoryListSeriaLizer()
    avg_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'image', 'product_name', 'price', 'product_type', 'subcategory',
                  'avg_rating', 'count_people']

    def avg_rating(self, obj):
        return obj.avg_rating()

    def count_people(self, obj):
        return obj.count_people()


class ReviewSeriaLizer(serializers.ModelSerializer):
    user = UserProfileReviewSeriaLizer()

    class Meta:
        model = Review
        fields = ['id','user', 'text', 'stars']

class ProductDetailSeriaLizer(serializers.ModelSerializer):
    image = ProductImageSeriaLizer(many=True, read_only=True)
    subcategory = SubCategoryListSeriaLizer()
    created_date = serializers.DateField(format='%d-%m-%Y %H:%M')
    reviews = ReviewSeriaLizer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ('product_name', 'subcategory', 'price',
                  'article_number', 'video','image', 'product_type',
                  'description', 'created_date', 'reviews', 'avg_rating', 'count_people')

    def avg_rating(self, obj):
        return obj.avg_rating()

    def count_people(self, obj):
        return obj.count_people()


class SubCategoryDetailSeriaLizer(serializers.ModelSerializer):
    products = ProductListSeriaLizer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()


    class Meta:
        model = SubCategory
        fields = ['subcategory', 'products']


class CategoryDetailSeriaLizer(serializers.ModelSerializer):
    sub_categories = SubCategoryListSeriaLizer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['category_name', 'sub_categories']



class CartItemSeriaLizer(serializers.ModelSerializer):
    product = ProductListSeriaLizer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(),
                                                    write_only=True,
                                                    source='product')
    get_total_price = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_id', 'quantity', 'get_total_price']

    def get_total_price(self, obj):
        return obj.get_total_price()


class CartSeriaLizer(serializers.ModelSerializer):
    items = CartItemSeriaLizer(many=True, read_only=True)
    get_total_price = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ['id', 'user', 'items', 'get_total_price']


    def get_total_price(self, obj):
        return obj.get_total_price()

class FavoriteSeriaLizer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class FavoriteItemSeriaLizer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteItem
        fields = '__all__'