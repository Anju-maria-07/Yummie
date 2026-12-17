from django.urls import path
from . import views 

urlpatterns=[
    path('create/', views.CreatePostView.as_view(), name='create-post'),
    path('', views.PostListView.as_view(), name='post-list'),
    path('<int:pk>/', views.PostDetailView.as_view(), name='post-detail'),
    path('<int:pk>/update/', views.PostUpdateView.as_view(), name='post-update'),
    path('<int:pk>/delete/', views.PostDeleteView.as_view(), name='post-delete'),
    path('<int:pk>/like/', views.LikePostView.as_view(), name='post-like'),
    path('<int:pk>/unlike/', views.UnlikePostView.as_view(), name='unlike-post'),
    path('comments/create/', views.CreateCommentView.as_view(), name='create-comments'),
    path('<int:post_id>/comments/', views.CommentListView.as_view(), name='post-comments'),
    path('comments/<int:pk>/update/', views.CommentUpdateView.as_view(), name='update-comment'),
    path('comments/<int:pk>/delete/', views.CommentDeleteView.as_view(), name='delete-comment'),
    path('<int:pk>/yumit/', views.YumItPostView.as_view(), name='post-yumit'),
    path('<int:pk>/remove-yumit/', views.RemoveYumItView.as_view(), name='remove-yumit'),
    path('comments/<int:pk>/like/', views.LikeCommentView.as_view(),name='like-comment'),
    path('comments/<int:pk>/unlike/', views.UnlikeCommentView.as_view(), name='unlike-comment'),
    path('user/<int:user_id>/', views.UserPostsView.as_view(), name='user-posts'),
    path('home-feed/', views.HomeFeedView.as_view(), name='home-feed'),
]