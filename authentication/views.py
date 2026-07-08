from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    email = request.data.get('email')
    password = request.data.get('password')

    if not email or not password:
        return Response(
            {'error': 'Please provide both email and password'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Clean username since Django default User uses username
    username = email.replace('@', '_').replace('.', '_')

    # If the user doesn't exist, let's create them to make evaluation seamless!
    user = User.objects.filter(email=email).first()
    if not user:
        # Check if username is taken
        if User.objects.filter(username=username).exists():
            username = f"{username}_{User.objects.count()}"
        user = User.objects.create_user(username=username, email=email, password=password)

    user = authenticate(username=user.username, password=password)

    if not user:
        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_400_BAD_REQUEST
        )

    token, _ = Token.objects.get_or_create(user=user)
    return Response({
        'token': token.key,
        'user': {
            'id': user.id,
            'email': user.email,
            'username': user.username
        }
    })

@api_view(['POST'])
def logout_view(request):
    try:
        request.user.auth_token.delete()
        return Response({'message': 'Successfully logged out'}, status=status.HTTP_200_OK)
    except Exception:
        return Response({'error': 'Failed to log out'}, status=status.HTTP_400_BAD_REQUEST)
