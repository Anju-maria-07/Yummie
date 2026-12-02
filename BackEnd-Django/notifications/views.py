from rest_framework import generics,status
from rest_framework.response import Response
from .serializers import NotifcationSerializer
from django.utils import timezone
from .models import Notification
from rest_framework.permissions import IsAuthenticated

# Create your views here.
class NotificationListView(generics.ListAPIView):

    serializer_class=NotifcationSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(
            recipient=self.request.user
            ).order_by('-created_at')

class MarkNotificationReadView(generics.UpdateAPIView):
    serializer_class=NotifcationSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(
            recipient=self.request.user)

    def update(self,request,*args,**kwargs):
        notification=self.get_object()

        if not notification.is_read:
            notification.is_read=True
            notification.read_at=timezone.now()
            notification.save()

        return Response(
            {"message":"Notification marked as read."},
            status=status.HTTP_200_OK
        )