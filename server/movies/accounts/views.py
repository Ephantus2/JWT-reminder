from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from django.contrib.auth import login
from .serializers import RegisterSerializer, LoginSerializer

from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

# Create your views here.

class RegisterView(APIView):
    def post(self, request):
        data = request.data
        serializers = RegisterSerializer(data=data)
        if serializers.is_valid():
            serializers.save()
            return Response({"message": "user created successfully"})
        return Response(serializers.errors)
        
"""    
class Loginview(APIView):
    def post(self, request):
        serializers = LoginSerializer(data=request.data)
        if serializers.is_valid():
            user = serializers.validated_data['user']
            login(request, user)
            return Response({"message": "login successfully", "id": user.id}, status=status.HTTP_200_OK)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
        """
        
class LoginView(APIView):
    permission_classes = [AllowAny]
    
    def post(self,request):
        user = authenticate(
            username = request.data.get('username'),
            password = request.data.get("password")
        )
        if not user:
            return Response({"detail": "Invalid credentials"}, status=401)
        
        refresh = RefreshToken.for_user(user)
        
        response = Response({"detail": "Login successfully"})
        
        response.set_cookie(
            key="access",
            value=str(refresh.access_token),
            httponly=True,
            secure=True,
            samesite="Lax"
        )
        response.set_cookie(
            key="refresh",
            value=str(refresh),
            httponly=True,
            secure=True,
            samesite='Lax'
        )
        return response
    
class LogoutView(APIView):
    def post(self, request):
        response = Response({"detail": "Logged out"})
        response.delete_cookie("access")
        response.delete_cookie("refresh")
        return response