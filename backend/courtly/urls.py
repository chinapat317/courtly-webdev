from django.urls import path, include
from django.contrib import admin
from accounts.views import RegisterView, MeView, AuthentikLoginView
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)

from django.conf import settings
from django.conf.urls.static import static
from rest_framework.renderers import JSONRenderer


# Custom JSON schema view
class SpectacularJSONAPIView(SpectacularAPIView):
    renderer_classes = [JSONRenderer]


urlpatterns = [
    # ===== Core APIs =====
    path("api/", include("booking.urls")),
    path("api/wallet/", include("wallet.urls")),

    # ===== Admin =====
    path("admin/", admin.site.urls),

    # ===== Authentik / allauth =====
    path("accounts/", include("allauth.urls")),

    # ===== Auth =====
    path("api/auth/register/", RegisterView.as_view(), name="register"),
    path("api/auth/login/", AuthentikLoginView.as_view(), name="login"),
    path("api/auth/me/", MeView.as_view(), name="me"),
    path("api/auth/", include("accounts.urls")),

    # ===== API Schema / Docs =====
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/schema.json", SpectacularJSONAPIView.as_view(), name="schema-json"),
    path("api/schema/swagger-ui/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/schema/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)