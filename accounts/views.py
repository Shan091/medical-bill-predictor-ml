from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token

@api_view(['POST'])
def register_api(request):
    """Creates a new user and returns a token."""
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({"status": "error", "message": "Username and password are required."}, status=400)

    if User.objects.filter(username=username).exists():
        return Response({"status": "error", "message": "Username already taken."}, status=400)

    user = User.objects.create_user(username=username, password=password)
    
    token = Token.objects.create(user=user)

    return Response({
        "status": "success", 
        "token": token.key,
        "message": "Registration successful!"
    }, status=201)


@api_view(['POST'])
def login_api(request):
    """Verifies credentials and returns a token."""
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)
    
    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            "status": "success", 
            "token": token.key,
            "message": "Logged in successfully!"
        }, status=200)
    else:
        return Response({
            "status": "error", 
            "message": "Invalid username or password."
        }, status=400)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_api(request):
    """Destroys the token, forcing the user to log in again."""
    try:
        request.user.auth_token.delete()
        return Response({"status": "success", "message": "Logged out successfully!"}, status=200)
    except Exception as e:
        return Response({"status": "error", "message": str(e)}, status=400)
        