from django.contrib import admin
from django.urls import path
from .views import (
    ProductList,
    ProductDetail,
    CollectionList
)

urlpatterns = [
    path("getProducts/", ProductList.as_view()),
    path("updateProducts/<int:id>/",ProductDetail.as_view()),
   
    path("collections/", CollectionList.as_view()),
]
