from rest_framework import serializers
from .models import Post,PostMedia,Comment
from django.db import transaction
from foodspots.serializers import FoodSpotSerializer
from users.serializers import PublicUserSerializer
from foodspots.models import FoodSpot

class PostMediaSerializer(serializers.ModelSerializer):

    class Meta:
        model=PostMedia
        fields='__all__'
        read_only_fields=['post','created_at','updated_at']


class PostSerializer(serializers.ModelSerializer):
    
    media= PostMediaSerializer(many=True, read_only=True)
    food_spot = FoodSpotSerializer(read_only=True)
    food_spot_id= serializers.PrimaryKeyRelatedField(
        queryset=FoodSpot.objects.all(),
        source='food_spot',
        write_only=True
    )
    user = PublicUserSerializer(read_only=True)
    likes_count=serializers.SerializerMethodField()
    is_liked=serializers.SerializerMethodField()
    yumits_count=serializers.SerializerMethodField()
    is_yumitted=serializers.SerializerMethodField()
    comments_count=serializers.SerializerMethodField()

    media_files= serializers.ListField(
        child=serializers.FileField(),
        write_only=True, required=False
    )
    def get_likes_count(self,obj):
        return obj.likes.count()

    def get_is_liked(self,obj):
        user=self.context['request'].user

        if user.is_authenticated:
            return obj.likes.filter(user=user).exists()

        return False

    def get_yumits_count(self,obj):
        return obj.yumits.count()

    def get_is_yumitted(self,obj):
        user=self.context['request'].user

        if user.is_authenticated:
            return obj.yumits.filter(user=user).exists()
        else:
            return False
    def get_comments_count(self,obj):
        return obj.comments.count()
    
    @transaction.atomic
    def create(self,validated_data):
        media_files=validated_data.pop('media_files',[])
        post=Post.objects.create(**validated_data)

        for index,file in enumerate(media_files):
            media_type= 'video' if file.content_type.startswith('video/') else 'image'
            PostMedia.objects.create(post=post,
                                     media_type=media_type,
                                     file=file,
                                     order=index)

        return post

    class Meta:
        model=Post
        fields='__all__'
        read_only_fields=['user','created_at','updated_at']


class CommentSerializer(serializers.ModelSerializer):

    user = PublicUserSerializer(read_only=True)
    replies= serializers.SerializerMethodField()
    likes_count=serializers.SerializerMethodField()
    is_liked=serializers.SerializerMethodField()

    def get_likes_count(self,obj):
        return obj.commentLikes.count()

    def get_is_liked(self,obj):

        user=self.context['request'].user

        if user.is_authenticated:
            return obj.commentLikes.filter(
                user=user).exists()
        else:
            return False
        
    def validate(self, attrs):
        post=attrs.get('post')
        reply_to=attrs.get('reply_to')

        if reply_to and post!= reply_to.post:
            raise serializers.ValidationError(
                'you cant reply to a comment from another post'
            )
        return attrs

    def get_replies(self,obj):
        return CommentSerializer(
            obj.replies.all(),
            many=True,
            context=self.context
        ).data
    class Meta:
        model= Comment
        fields='__all__'
        read_only_fields=['user','created_at','updated_at']