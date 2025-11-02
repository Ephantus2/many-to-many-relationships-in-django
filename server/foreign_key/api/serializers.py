from rest_framework import serializers
from .models import Actor, Movie

class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'name', 'age']
        
    
class MovieSerializer(serializers.ModelSerializer):
    actor = serializers.PrimaryKeyRelatedField(
        queryset = Actor.objects.all(),
        write_only=True
    )
    actor_details = ActorSerializer(source='actor', read_only=True)
    
    class Meta:
        model = Movie
        fields = ['id', 'title', 'release_year', 'actor', 'actor_details']