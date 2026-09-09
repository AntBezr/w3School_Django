from django.urls import include, path 
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('members', views.MembersViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('',views.main, name='main'),
    path('members/', views.members, name='members'),
    path('members/details/<int:id>', views.details, name='details'),
    path('testing/', views.testing, name='testing'),
]