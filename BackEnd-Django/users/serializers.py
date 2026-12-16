from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','username','email','password']
        extra_kwargs = {
           'password':{'write_only':True}
        }
        
    def create(self,validated_data):
        return User.objects.create_user(**validated_data)

class PublicUserSerializer(serializers.ModelSerializer):

    class Meta:
        model =User
        fields=['id','username','profile_picture']

class UserProfileSerializer(serializers.ModelSerializer):

    followers_count=serializers.SerializerMethodField()
    following_count=serializers.SerializerMethodField()

    def get_followers_count(self,obj):
        return obj.follower.count()

    def get_following_count(self,obj):
        return obj.following.count()


    class Meta:
        model=User
        fields=['id','username',
                'profile_picture',
                'followers_count',
                'following_count']