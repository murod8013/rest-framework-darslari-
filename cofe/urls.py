from django.urls import path
from cofe.views import (
    MenuItemListAPIView,
    MenuItemCreateAPIView,
    MenuItemDetailAPIView,
    MenuItemUpdateAPIView,
    MenuItemDeleteAPIView,
    MenuDetailUpdateDestroyAPIView,
    CategoryCreateAPIView,
    CategoryDetailUpdateDestroyAPIView,

)
from . import views
urlpatterns = [
    # Root URL -> Category list ko‘rsatadi
    path("", MenuItemListAPIView.as_view()),

    # MenuItem CRUD
    path("create/", MenuItemCreateAPIView.as_view()),
    path("list/", MenuItemListAPIView.as_view()),
    path("detail/<int:pk>/", MenuItemDetailAPIView.as_view()),
    path("update/<int:pk>/", MenuItemUpdateAPIView.as_view()),
    path("delete/<int:pk>/", MenuItemDeleteAPIView.as_view()),
    path("create/list/menu", MenuItemListAPIView.as_view()),
    path("create/list/menu/<int:pk>", MenuDetailUpdateDestroyAPIView.as_view()),

    # Category CRUD
    path("category/create", CategoryCreateAPIView.as_view()),
    path("category/detail/update/destroy/<int:pk>", CategoryDetailUpdateDestroyAPIView.as_view()),
    path("category/list", MenuItemListAPIView.as_view()),
]