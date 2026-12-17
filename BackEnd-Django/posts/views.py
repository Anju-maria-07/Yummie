from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from .pagination import PostPagination
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .serializers import PostSerializer, CommentSerializer
from .models import Post, PostLike, Comment, YumIt, CommentLike
from connections.models import Follow
from notifications.models import Notification
from .permissions import IsPostOwner, IsCommentOwner

# Create your views here.
class CreatePostView(generics.CreateAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]
    parser_classes=[MultiPartParser,FormParser]

    
    def perform_create(self,serializer):
        serializer.save(user=self.request.user)

class PostListView(generics.ListAPIView):
    queryset= Post.objects.select_related('user','food_spot').prefetch_related('media')
    serializer_class= PostSerializer
    permission_classes=[IsAuthenticated]
    pagination_class=PostPagination

class PostDetailView(generics.RetrieveAPIView):
    queryset=Post.objects.select_related(
        'user','food_spot'
        ).prefetch_related('media')

    serializer_class=PostSerializer
    permission_classes=[IsAuthenticated]

class PostUpdateView(generics.UpdateAPIView):
    queryset=Post.objects.all()
    serializer_class=PostSerializer
    permission_classes=[IsAuthenticated, IsPostOwner]

class PostDeleteView(generics.DestroyAPIView):
    queryset=Post.objects.all()
    serializer_class=PostSerializer
    permission_classes=[IsAuthenticated , IsPostOwner]

class LikePostView(generics.GenericAPIView):
    queryset=Post.objects.all()
    permission_classes=[IsAuthenticated]

    def post(self,request,*args,**kwargs):
        post=self.get_object()
        like , created =PostLike.objects.get_or_create(
            post=post,
            user=request.user
        )

        if created:
            return Response(
                {'message':'Post Liked Successfully'},
                status=status.HTTP_201_CREATED
            )
        return Response(
            {'message':'Already liked the post'},
            status=status.HTTP_200_OK
        )

class UnlikePostView(generics.GenericAPIView):
    queryset=Post.objects.all()
    permission_classes=[IsAuthenticated]

    def delete(self,request,*args,**kwargs):
        post=self.get_object()

        like=PostLike.objects.filter(
            post=post,
            user=request.user
        ).first()

        if like is None:
            return Response(
            {'message':'you have not liked the post yet.'},
            status=status.HTTP_404_NOT_FOUND
            )

        like.delete()
        return Response(
            {'message':'unliked the post successfully'},
            status=status.HTTP_200_OK
        )

class CreateCommentView(generics.CreateAPIView):
    queryset=Comment.objects.all()
    serializer_class=CommentSerializer
    permission_classes=[IsAuthenticated]

    def perform_create(self,serializer):
        comment=serializer.save(user=self.request.user)

        if comment.reply_to:
            recipient=comment.reply_to.user

        else:
            recipient=comment.post.user

        if recipient != self.request.user:
            Notification.objects.create(
                recipient=recipient,
                actor=self.request.user,
                comment=comment,
                post=comment.post,
                notification_type='comment'
            )


class CommentListView(generics.ListAPIView):
    serializer_class= CommentSerializer
    permission_classes= [IsAuthenticated]

    def get_queryset(self):
        post_id= self.kwargs['post_id']
        return Comment.objects.filter(
            post_id=post_id,
            reply_to__isnull=True)

class CommentUpdateView(generics.UpdateAPIView):

    queryset=Comment.objects.all()
    serializer_class=CommentSerializer
    permission_classes=[IsAuthenticated,IsCommentOwner]

class CommentDeleteView(generics.DestroyAPIView):
    queryset=Comment.objects.all()
    serializer_class=CommentSerializer
    permission_classes=[IsAuthenticated,IsCommentOwner]

class YumItPostView(generics.GenericAPIView):
    queryset=Post.objects.all()
    permission_classes=[IsAuthenticated]

    def post(self,request,*args,**kwargs):
        post=self.get_object()

        yumit, created = YumIt.objects.get_or_create(
            post=post,
            user=request.user
        )
        if created:
            return Response(
                {"message":"YumIt the post successfully!"},
                status= status.HTTP_201_CREATED
            )

        return Response(
            {"message":"you have already YumIt'd the  post!"},
            status= status.HTTP_200_OK
        )

class RemoveYumItView(generics.GenericAPIView):
    queryset=Post.objects.all()
    permission_classes=[IsAuthenticated]

    def delete(self,request,*args,**kwargs):
        post=self.get_object()

        yumit=get_object_or_404(
            YumIt,
            post=post,
            user=request.user
        )
        yumit.delete()
        return Response(
            {"message":"Removed YumIt successfully!"},
            status=status.HTTP_200_OK
        )

class LikeCommentView(generics.GenericAPIView):
    queryset=Comment.objects.all()
    permission_classes=[IsAuthenticated]

    def post(self,request,*args,**kwargs):
        comment=self.get_object()

        like, created=CommentLike.objects.get_or_create(
         comment=comment,
         user=request.user
        )

        if created:
            return Response(
                {"message":"you have successfully liked the comment."},
                status=status.HTTP_201_CREATED
            )
        else:
            return Response(
                {"message":"you already liked the comment."},
                status=status.HTTP_200_OK
            )
        
class UnlikeCommentView(generics.GenericAPIView):
    queryset=Comment.objects.all()
    permission_classes=[IsAuthenticated]

    def delete(self,request,*args,**kwargs):
        comment=self.get_object()
        user=request.user

        like=CommentLike.objects.filter(
            user=user,
            comment=comment
            ).first()

        if like is None:
            return Response(
                {"message":"you havnt liked the comment yet!"},
                status=status.HTTP_404_NOT_FOUND
            )

        like.delete()
        return Response(
                {"message":"you have disliked the comment successfully!"},
                status=status.HTTP_200_OK
            )

class UserPostsView(generics.ListAPIView):
    serializer_class=PostSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        user_id=self.kwargs['user_id']
        return Post.objects.filter(user_id=user_id)

class HomeFeedView(generics.ListAPIView):
    serializer_class=PostSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):

        follow=Follow.objects.filter(follower=self.request.user)

        return Post.objects.filter(
            user_id__in=follow.values_list('following_id', flat=True)
        ).order_by('-created_at')