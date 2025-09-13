# movie_review_app/serializers.py
from rest_framework import serializers
from .models import Movie, Review, Genre
from django.contrib.auth.models import User

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']

class ReviewSerializer(serializers.ModelSerializer):
    reviewer = UserSerializer(read_only=True)
    movie = serializers.PrimaryKeyRelatedField(read_only=True) # or use a custom serializer for movie details

    class Meta:
        model = Review
        fields = ['id', 'movie', 'reviewer', 'rating', 'comment', 'created_at']

class MovieSerializer(serializers.ModelSerializer):
    genres = GenreSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Movie
        fields = ['id', 'title', 'director', 'actors', 'genres', 'release_date', 'reviews']