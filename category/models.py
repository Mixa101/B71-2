from django.db import models


# Create your models here.
class Product(models.Model):
    name = models.CharField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(
        "Category", models.SET_NULL, null=True, related_name="products"
    )
    image = models.ImageField(null=True, upload_to="products/")


class ProductVersion(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="product_versions"
    )
    version_name = models.CharField()
    size = models.FloatField()
    price = models.FloatField()
    release_date = models.DateField()
    minimal_requirements = models.JSONField()


class Category(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name
