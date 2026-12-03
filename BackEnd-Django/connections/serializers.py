from rest_framework import serializers
from .models import Follow

class FollowSerializer(serializers.ModelSerializer):

    def validate_following(self,value):
        user=self.context['request'].user

        if value==user:
            raise serializers.ValidationError(
                'you cant follow yourself'
            )

        if Follow.objects.filter(
            following=value,
            follower=user
        ).exists():
            raise serializers.ValidationError(
                'you are already following this user!'
            )
        return value
            
        
    class Meta:
        model=Follow
        fields='__all__'
        read_only_fields=['follower','created_at']