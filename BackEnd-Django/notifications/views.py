from rest_framework import generics
from .serializers import NotifcationSerializer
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