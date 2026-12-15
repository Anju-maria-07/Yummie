from django.urls import path
from . import views

urlpatterns=[
    path('follow/', views.FollowView.as_view(), name='follow-user'),
    path('unfollow/<int:user_id>/', views.UnfollowView.as_view(), name='unfollow-user'),
    path('followers/', views.FollowersListView.as_view(), name='followers-list'),
    path('following/', views.FollowingListView.as_view(), name='following-list'),
    path('status/<int:user_id>/', views.FollowStatusView.as_view(), name='follow-status'),
]