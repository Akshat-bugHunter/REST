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
from rest_framework.views import APIView


class ProductList(APIView):
    def post(self, request):
        serializer = WriteProductSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def get(self, request):
        products = Product.objects.all()

        serializer = ReadProductSerializer(products, many=True)
        return Response(serializer.data)


class ProductDetail(APIView):
    instance = Product.objects.get(id=id)
    def put(self, request, id):
        

        serializer = WriteProductSerializer(self.instance, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def patch(self, request, id):
    
        serializer = WriteProductSerializer(self.instance, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def delete(self, request, id):
        
        self.instance.delete()
        return Response({"message": "Deleted Successfully"})


class CollectionList(APIView):

    def get(self, request):

        collection = Collection.objects.annotate(product_count=Count("products"))
        serializer = CollectionSerializer(collection, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):

        serializer = CollectionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)
