from django.shortcuts import render
from .serializers import (
    CollectionSerializer,
    WriteProductSerializer,
    ReadProductSerializer,
)
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product, Collection
from rest_framework import status
from django.db.models import Count
from rest_framework.views import APIView
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import ListModelMixin, CreateModelMixin,RetrieveModelMixin,DestroyModelMixin,UpdateModelMixin


class ProductList(ListModelMixin, CreateModelMixin, GenericAPIView):
    queryset = Product.objects.all()
    
    def get_serializer_class(self):
        if self.request.method=='POST':
            return WriteProductSerializer
        return ReadProductSerializer
       

    def post(self, request):
        return self.create(request)
        # serializer = WriteProductSerializer(data=request.data)

        # if serializer.is_valid():
        #     serializer.save()
        #     return Response(serializer.data)
        # return Response(serializer.errors)

    def get(self, request):
        return self.list(request)
        # products = Product.objects.all()

        # serializer = ReadProductSerializer(products, many=True)
        # return Response(serializer.data)


class ProductDetail(GenericAPIView,DestroyModelMixin,UpdateModelMixin,RetrieveModelMixin):
    queryset=Product.objects.all()
    serializer_class=WriteProductSerializer

    # def get_object(self, id):
    #     return get_object_or_404(Product, id=id)

    def put(self, request, pk):
        return self.update(request)

        # instance = self.get_object(pk)

        # serializer = WriteProductSerializer(instance, data=request.data)

        # if serializer.is_valid():
        #     serializer.save()
        #     return Response(serializer.data)

        # return Response(serializer.errors)

    def patch(self, request, pk):
        return self.partial_update(request)
        # instance = self.get_object(id)

        # serializer = WriteProductSerializer(instance, data=request.data, partial=True)

        # if serializer.is_valid():
        #     serializer.save()
        #     return Response(serializer.data)

        # return Response(serializer.errors)

    def delete(self, request, pk):
        return self.destroy(request)
        # instance = self.get_object(id)
        # instance.delete()

        # return Response({"message": "Deleted Successfully"})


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
