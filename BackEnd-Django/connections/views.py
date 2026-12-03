from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Follow
from .serializers import FollowSerializer
from notifications.models import Notification

# Create your views here.

class FollowView(generics.CreateAPIView):
    queryset=Follow.objects.all()
    serializer_class=FollowSerializer
    permission_classes=[IsAuthenticated]

    def perform_create(self,serializer):
        follow=serializer.save(follower=self.request.user)

        if follow.following != self.request.user:
            Notification.objects.create(
                recipient=follow.following,
                actor=self.request.user,
                notification_type='follow'
            )
        