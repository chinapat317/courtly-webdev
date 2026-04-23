import pytz
from django.contrib.auth import get_user_model
from django.shortcuts import redirect
from django.urls import reverse
from django.utils import timezone
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import RegisterSerializer, MeSerializer, AddCoinSerializer
from wallet.models import Wallet

User = get_user_model()


class AuthentikLoginView(APIView):
    """
    Redirect browser-based login to Authentik OIDC.
    Django admin login remains at /admin/login/.
    """
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return redirect(reverse("openid_connect_login", kwargs={"provider_id": "authentik"}))

    def post(self, request):
        return redirect(reverse("openid_connect_login", kwargs={"provider_id": "authentik"}))


# --- REGISTER ---
class RegisterView(generics.CreateAPIView):
    """
    POST /api/auth/register/
    Body accepts: username, email, password, confirm, firstname, lastname, accept
    (serializer maps firstname/lastname -> first_name/last_name)
    """
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


# --- ME ---
class MeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        wallet, _ = Wallet.objects.get_or_create(user=user, defaults={"balance": 1000})

        data = MeSerializer(user).data
        data["role"] = getattr(user, "role", "player")
        data["balance"] = wallet.balance

        if user.last_login:
            bangkok_tz = pytz.timezone("Asia/Bangkok")
            local_time = timezone.localtime(user.last_login, bangkok_tz)
            data["lastLogin"] = local_time.strftime("%Y-%m-%d %H:%M:%S")
        else:
            data["lastLogin"] = None

        return Response(data, status=status.HTTP_200_OK)

    def patch(self, request):
        ser = MeSerializer(instance=request.user, data=request.data, partial=True)
        ser.is_valid(raise_exception=True)
        ser.save()
        return Response(ser.data, status=status.HTTP_200_OK)

    def post(self, request):
        ser = MeSerializer(instance=request.user, data=request.data, partial=True)
        ser.is_valid(raise_exception=True)
        ser.save()
        return Response(ser.data, status=status.HTTP_200_OK)


class AddCoinView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        ser = AddCoinSerializer(data=request.data, context={"request": request})
        ser.is_valid(raise_exception=True)
        user = ser.save()
        return Response({"ok": True, "new_balance": user.coin_balance}, status=status.HTTP_200_OK)


class UserDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"detail": "User not found."}, status=status.HTTP_404_NOT_FOUND)

        wallet, _ = Wallet.objects.get_or_create(user=user, defaults={"balance": 1000})
        data = MeSerializer(user).data
        data["role"] = getattr(user, "role", "player")
        data["balance"] = wallet.balance

        if user.last_login:
            bangkok_tz = pytz.timezone("Asia/Bangkok")
            local_time = timezone.localtime(user.last_login, bangkok_tz)
            data["lastLogin"] = local_time.strftime("%Y-%m-%d %H:%M:%S")
        else:
            data["lastLogin"] = None

        return Response(data, status=status.HTTP_200_OK)