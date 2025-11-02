from rest_framework import serializers
from .models import Actor, Movie, Viewer

# convert to json
#actor model
class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'name', 'age']
        
   #viewer model     
class ViewerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Viewer
        fields = ['id', 'name', 'country']
        
    
class MovieSerializer(serializers.ModelSerializer):
    actor = serializers.PrimaryKeyRelatedField(
        queryset = Actor.objects.all(),
        write_only=True
    )
    actor_details = ActorSerializer(source='actor', read_only=True)
    
    viewers = ViewerSerializer(many=True, read_only=True)
    viewer_ids = serializers.PrimaryKeyRelatedField(
        queryset = Viewer.objects.all(),
        write_only=True,
        many=True
    )
    
    class Meta:
        model = Movie
        fields = ['id', 'title', 'release_year', 'actor', 'actor_details', 'viewers', 'viewer_ids']
        
    def create(self, validated_data):
        viewer_ids = validated_data.pop('viewer_ids', [])
        movie = Movie.objects.create(**validated_data)
        movie.viewers.set(viewer_ids)
        return movie