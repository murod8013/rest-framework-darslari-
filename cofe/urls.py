from django.urls import path

from cofe.models import MenuItem
from cofe.views import MenuItemListAPIView, MenuItemCreateAPIView, MenuItemDetailAPIView, MenuItemUpdateAPIView, \
    MenuItemDeleteAPIView

# from config.urls import urlpatterns




urlpatterns = [
    path( "create/", MenuItemCreateAPIView.as_view()),
    path( "list/", MenuItemListAPIView.as_view()),
    path( "detail/<int:pk>/", MenuItemDetailAPIView.as_view()),
    path( "update/<int:pk>/", MenuItemUpdateAPIView.as_view()),
    path( "delete/<int:pk>/", MenuItemDeleteAPIView.as_view()),
]