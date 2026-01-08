from rest_framework import serializers
from .models import Actor, viewers, Movie

class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'name', 'age', 'country']
        
class ViewerSerializer(serializers.ModelSerializer):
    class Meta:
        model = viewers
        fields = ['id', 'name', 'country']
        
class MovieSerializer(serializers.ModelSerializer):
    actor = serializers.PrimaryKeyRelatedField(
        queryset = Actor.objects.all(),
        write_only = True
    )
    viewers = serializers.PrimaryKeyRelatedField(
        queryset = viewers.objects.all(),
        write_only = True,
        many=True
    )
    
    actor_details = ActorSerializer(source='actor', read_only=True)
    
    viewer_details = ViewerSerializer(source='viewers', read_only=True, many=True)
    
    class Meta:
        model = Movie
        fields = ['id', 'title', 'release_year', 'actor', 'viewers', 'slug','actor_details', 'viewer_details']
        
