from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Movie, viewers, Actor
from .serializers import MovieSerializer, ActorSerializer, ViewerSerializer

# Create your views here.

class ActorView(APIView):
    def get(self, request):
        actors = Actor.objects.all()
        serializers = ActorSerializer(actors, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        data = request.data
        
        serializers = ActorSerializer(data=data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_201_CREATED)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)


class ViewerView(APIView):
    def get(self, request):
        actors = viewers.objects.all()
        serializers = ViewerSerializer(actors, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        data = request.data
        
        serializers = ViewerSerializer(data=data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_201_CREATED)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
    
class MoviesView(APIView):
    def get(self, request):
        movies = Movie.objects.all()
        serializers = MovieSerializer(movies, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        data = request.data
        
        serializers = MovieSerializer(data=data)
        
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_201_CREATED)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
