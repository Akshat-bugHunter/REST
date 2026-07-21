from django.contrib import admin
from django.urls import path
from .views import create_product,get_products,update_product,partial_update,delete_product,list_collection
urlpatterns = [
    
    path('products/',create_product),
    path("getProducts/", get_products),
    path("updateProducts/<int:id>/", update_product),
    path("partialUpdate/<int:id>/", partial_update),
    path("delete/<int:id>/", delete_product),
    path("collections/", list_collection)
   
]