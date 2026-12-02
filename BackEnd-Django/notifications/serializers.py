from rest_framework import serializers
from .models import Notification
from users.serializers import PublicUserSerializer
from  posts.serializers import CommentSerializer

class NotificationSerializer(serializers.ModelSerializer):

    actor=PublicUserSerializer(read_only=True)
    comment=CommentSerializer(read_only=True)

    class Meta:
        model=Notification
        fields='__all__'