from rest_framework import serializers
from .models import Product, Collection


class CollectionSerializer(serializers.ModelSerializer):
    product_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Collection
        fields = ["id", "title", "created_at", "updated_at", "product_count"]


class ReadProductSerializer(serializers.ModelSerializer):
    collection = CollectionSerializer()

    class Meta:
        model = Product
        fields = [
            "id",
            "title",
            "collection",
            "description",
            "inventory",
            "price",
            "created_at",
            "updated_at",
        ]


class WriteProductSerializer(serializers.ModelSerializer):
    # collection = CollectionSerializer()

    class Meta:
        model = Product
        fields = [
            "id",
            "title",
            "collection",
            "description",
            "inventory",
            "price",
            "created_at",
            "updated_at",
        ]
