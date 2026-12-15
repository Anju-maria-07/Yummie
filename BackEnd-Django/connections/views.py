from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from .models import Follow
from .serializers import FollowSerializer,FollowersListSerializer,FollowingListSerializer
from notifications.models import Notification
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from users.serializers import PublicUserSerializer
from django.contrib.auth import get_user_model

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

class UnfollowView(APIView):
    permission_classes=[IsAuthenticated]

    def delete(self,request,user_id):
        follow=get_object_or_404(
            Follow,
            follower=request.user,
            following_id=user_id
        )

        follow.delete()

        return Response(
            {'message':'user sucessfully unfollowed!'},
            status=status.HTTP_200_OK
        )

class FollowersListView(generics.ListAPIView):

    serializer_class=FollowersListSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Follow.objects.filter(
            following=self.request.user
        ).select_related('follower')

class FollowingListView(generics.ListAPIView):

    serializer_class=FollowingListSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Follow.objects.filter(
            follower=self.request.user
        ).select_related('following')

class FollowStatusView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self,request,user_id):
        is_following=Follow.objects.filter(
            follower=request.user,
            following_id=user_id
        ).exists()

        return Response(
            {'is_following':is_following},
            status=status.HTTP_200_OK
        )