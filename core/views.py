from django.shortcuts import render
from .serializers import ProductSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product

@api_view(['POST'])
def create_product(request):
    serializer=ProductSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

@api_view(['GET'])
def get_products(request):
    products=Product.objects.all()

    serializer=ProductSerializer(products,many=True)
    return Response(serializer.data)

@api_view(['PUT'])
def update_product(request, id):
    products=Product.objects.get(id=id)
    
    serializer=ProductSerializer(products,data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)
    
@api_view(['PATCH'])
def partial_update(request, id):
    products=Product.objects.get(id=id)
    serializer=ProductSerializer(products,data=request.data,partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)
    

@api_view(['DELETE'])

def delete_product(request, id):
    products=Product.objects.get(id=id)
    products.delete()
    return Response({"message":"Deleted Successfully"})
    