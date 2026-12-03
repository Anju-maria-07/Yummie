from django.urls import path
from . import views

urlpatterns=[
    path('follow/', views.FollowView.as_view(), name='follow-user'),
]