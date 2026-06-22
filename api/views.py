from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Movie
from .serializers import MovieSerializer

# Handles GET (List) and POST (Create)
class MovieListCreateView(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

# Handles GET (Retrieve), PUT/PATCH (Update), and DELETE (Destroy)
class MovieDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer