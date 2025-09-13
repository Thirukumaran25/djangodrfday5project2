# movie_review_app/views.py
from django.shortcuts import render
from rest_framework import viewsets, filters
from rest_framework.pagination import LimitOffsetPagination
from django_filters.rest_framework import DjangoFilterBackend
from .models import Movie, Review
from .serializers import MovieSerializer, ReviewSerializer

class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['title', 'actors']
    pagination_class = LimitOffsetPagination

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['movie', 'rating', 'reviewer']
    ordering_fields = ['rating', 'created_at']


def movie_detail_view(request, pk):
    return render(request, 'movie_detail.html')

def review_list_view(request):
    return render(request, 'review_list.html')

def new_movie_view(request):
    return render(request, 'new_movie.html')

def movie_list_view(request):
    return render(request, 'movie_list.html')