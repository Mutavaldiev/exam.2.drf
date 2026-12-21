from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from .views import *
from .views import EventDetailAPIView, CategoryListAPIView



urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),
    path('profile/', ProfileAPIView.as_view(), name='profile'),
    path('events/', EventCreateList.as_view(), name='events'),
    path('events/list/', EventListAPIView.as_view(), name='event-list'),
    path('events/<int:pk>/', EventDetailAPIView.as_view(), name='event-detail'),
    path('events/<int:pk>/order/', Orderview.as_view(), name='create-order'),
    path('my-orders/', MyOrderview.as_view(), name='my-orders'),
    path('orders/<int:pk>/cancel/', CancelOrderAPIView.as_view(), name='cancel-order'),
    path("categories/", CategoryListAPIView.as_view(), name="category-list"),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]