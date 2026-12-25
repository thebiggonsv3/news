from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.views.static import serve


urlpatterns = [
    path("", serve, {"path": "web/index.html", "document_root": settings.BASE_DIR}),
    path("admin/", admin.site.urls),
    path("api/", include("API.urls")),
]
