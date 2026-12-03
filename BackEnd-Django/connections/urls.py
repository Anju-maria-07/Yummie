from django.urls import path
from . import views

urlpatterns=[
    path('follow/', views.FollowView.as_view(), name='follow-user'),
    path('unfollow/<int:user_id>/', views.UnfollowView().as_view(), name='unfollow-user'),
]