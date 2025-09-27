# backend/urls.py

from django.contrib import admin
from django.urls import path, include              # ← you must import include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,                             # ← optional but recommended
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/", include("authentication.urls")),   # ✅ adds /api/me/
    path('api/', include('fines.urls')),
]

