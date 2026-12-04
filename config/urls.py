from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("events/", include("events.urls")),
    path("", include("accounts.urls")),
]

# shortcut: profile photos are served by Django from local disk, which Render's free tier wipes on redeploy;
# move them to Supabase Storage if photos must survive redeploys.
urlpatterns.insert(0, re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}))
