from django.urls import path

urlpatterns=[
    path('', views.NotificationListView.as_view(), name='notification-list')
]