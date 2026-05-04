from rest_framework.routers import SimpleRouter   
from django.urls import path, include
from .views import *

router = SimpleRouter()
router.register('categories', CategoryViewSet) 
router.register('books', BookViewSet)


urlpatterns = [
    path('', include(router.urls)),
    ]