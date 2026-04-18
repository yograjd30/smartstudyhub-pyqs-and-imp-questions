from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('papers/', include('papers.urls')),
    path('users/', include('users.urls')),
]