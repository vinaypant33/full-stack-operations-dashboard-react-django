from django.http import JsonResponse
from django.urls import path

from .views import auth


def health(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("health", health),
    path("auth/csrf", auth.csrf),
    path("auth/login", auth.login_view),
    path("auth/logout", auth.logout_view),
    path("auth/me", auth.me),
]
