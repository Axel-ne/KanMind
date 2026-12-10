from django.contrib.auth import authenticate, get_user_model
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from .serializers import (
    LoginSerializer,
    RegistrationSerializer,
    UserCheckSerializer,
)


User = get_user_model()


class RegistrationView(APIView):
    """Handle new user registration requests."""

    def post(self, request):
        """Create a new user and return an authentication token."""
        serializer = RegistrationSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST,
            )

        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)

        return Response(
            {
                "token": token.key,
                "fullname": user.fullname,
                "email": user.email,
                "user_id": user.id,
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):
    """Handle user login requests."""

    def post(self, request):
        """Authenticate a user and return an authentication token."""
        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST,
            )

        user = authenticate(
            email=serializer.validated_data["email"],
            password=serializer.validated_data["password"],
        )

        if user is None:
            return Response(
                {"detail": "Invalid email or password."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        token, _ = Token.objects.get_or_create(user=user)

        return Response(
            {
                "token": token.key,
                "fullname": user.fullname,
                "email": user.email,
                "user_id": user.id,
            }
        )


class EmailCheckView(APIView):
    """Handle authenticated user email lookup requests."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Return public user data for the requested email address."""
        email = request.query_params.get("email")
        user = User.objects.filter(email=email).first()

        if user is None:
            return Response(
                {"detail": "User not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = UserCheckSerializer(user)
        return Response(serializer.data)