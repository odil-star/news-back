import django_filters
from rest_framework import generics
from .models import Category, News
from .serializers import CategorySerializer, NewsSerializer, NewsListSerializer


class NewsFilter(django_filters.FilterSet):
    category__slug = django_filters.CharFilter(
        field_name='category__slug',
        lookup_expr='exact',
    )

    class Meta:
        model = News
        fields = ['category']


class CategoryListCreateView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class NewsListCreateView(generics.ListCreateAPIView):
    queryset = News.objects.select_related('category').all()
    filterset_class = NewsFilter
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'title']
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return NewsListSerializer
        return NewsSerializer


class NewsRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = News.objects.select_related('category').all()
    serializer_class = NewsSerializer
