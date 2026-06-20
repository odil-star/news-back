from rest_framework import serializers
from .models import Category, News


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']


class NewsSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = News
        fields = [
            'id',
            'title',
            'content',
            'image',
            'category',
            'category_name',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['created_at', 'updated_at']


class NewsListSerializer(serializers.ModelSerializer):
    """Краткое представление для списка новостей."""
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = News
        fields = ['id', 'title', 'image', 'category', 'category_name', 'created_at']
