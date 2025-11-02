from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from .models import Actor, Movie, Viewer
from .serializers import MovieSerializer, ActorSerializer, ViewerSerializer

# get and create user  class
class ActorView(APIView):
    # get all actors from the database
    
    def get(self, request):
        actors = Actor.objects.all()
        serializers = ActorSerializer(actors, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    
    # create a new actor
    
    def post(self, request):
        data = request.data
        serializers = ActorSerializer(data=data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_200_OK)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
    
# get and create movie class

class MovieView(APIView):
    
    # get all movies in the database
    def get(self, request):
        movies = Movie.objects.select_related('actor').prefetch_related('viewers').all()
        serializers = MovieSerializer(movies, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    
    #create a new movie in the database
    
    def post(self, request):
        data =request.data
        serializers = MovieSerializer(data=data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_200_OK)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
    
#get and create a viewer

class ViewerView(APIView):
    
    #get all viewers from the database
    def get(self, request):
        viewers = Viewer.objects.all()
        serializers = ViewerSerializer(viewers, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        data = request.data
        serializers = ViewerSerializer(data=data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_200_OK)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)