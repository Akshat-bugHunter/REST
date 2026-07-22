from django.db import models

# Create your models here.


class Collection(models.Model):
    title = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Product(models.Model):
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    collection = models.ForeignKey(
        to=Collection, on_delete=models.CASCADE, related_name="products"
    )
    description = models.TextField()
    inventory = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title
