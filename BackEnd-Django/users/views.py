from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status,generics
from django.contrib.auth import authenticate, login, logout
from django.middleware.csrf import get_token
from django.views.decorators.csrf import ensure_csrf_cookie, csrf_protect
from rest_framework.permissions import IsAuthenticated

from .serializers import UserSerializer,UserProfileSerializer
from .models import User
# Create your views here.

@api_view(['POST'])
def register_user(request):
    serializer=UserSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@csrf_protect
@api_view(['POST'])
def login_user(request):
    username=request.data.get('username')
    password=request.data.get('password')

    user=authenticate(
        request,
        username=username,
        password=password)

    if user is None:
        return Response(
            {'error':'Invalid username or password'},
            status=status.HTTP_400_BAD_REQUEST
        )
    login(request,user)
    return Response(
        {'message':'Login successful'},
        status=status.HTTP_200_OK
    )

@ensure_csrf_cookie
@api_view(['GET'])
def csrf_token(request):
    return Response({'csrfToken': get_token(request)})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user(request):
    return Response({
        'id':request.user.id,
        'username':request.user.username,
        'email':request.user.email
    })

@csrf_protect
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):
    logout(request)
    return Response(
        {
            'message':'Logout successful'
        },
        status=status.HTTP_200_OK
    )

class UserProfileView(generics.RetrieveAPIView):

    queryset=User.objects.all()
    serializer_class=UserProfileSerializer
    permission_classes=[IsAuthenticated]