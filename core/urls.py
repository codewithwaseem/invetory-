from django.conf import settings
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('dashboard.urls')),
    path('products/', include('products.urls')),
    path('userprofile/', include('userprofile.urls')),
    path('category/', include('category.urls')),
    
    path('accounts/', include('accounts.urls')),
    path('admin/', admin.site.urls),
]

