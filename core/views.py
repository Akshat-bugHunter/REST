from django.shortcuts import render
from .serializers import (
    CollectionSerializer,
    WriteProductSerializer,
    ReadProductSerializer,
)
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product, Collection
from rest_framework import status
from django.db.models import Count


@api_view(["POST"])
def create_product(request):
    serializer = WriteProductSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(["GET"])
def get_products(request):
    products = Product.objects.all()

    serializer = ReadProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(["PUT"])
def update_product(request, id):
    products = Product.objects.get(id=id)

    serializer = WriteProductSerializer(products, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(["PATCH"])
def partial_update(request, id):
    products = Product.objects.get(id=id)
    serializer = WriteProductSerializer(products, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(["DELETE"])
def delete_product(request, id):
    product = Product.objects.get(id=id)
    product.delete()
    return Response({"message": "Deleted Successfully"})


@api_view(["POST", "GET"])
def list_collection(request):
    if request.method == "GET":
        collection = Collection.objects.annotate(product_count=Count("products"))
        serializer = CollectionSerializer(collection, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = CollectionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

    return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)
