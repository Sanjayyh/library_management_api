from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView
from .views import home

urlpatterns = [
    path('', home), 
    path('admin/', admin.site.urls),
    path('register/', include('users.urls')),
    path('login/', TokenObtainPairView.as_view()),
    path('books/', include('books.urls')),
    path('', include('borrow.urls')),
]
