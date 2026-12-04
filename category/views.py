# Create your views here.


import json

from django.http.request import HttpRequest
from django.shortcuts import redirect, render

from category.models import Product


def product_list(request: HttpRequest):
    products = Product.objects.filter()

    price_order = request.GET.get("price_order")

    if price_order:
        if price_order == "gte":
            products = products.order_by("price")
        else:
            products = products.order_by("-price")
    price_min = request.GET.get("price_min")
    price_max = request.GET.get("price_max")
    if price_min:
        products = products.filter(price__gte=price_min)

    if price_max:
        products = products.filter(price__lte=price_max)

    search = request.GET.get("search")

    if search:
        products = products.filter(name__icontains=search)

    return render(request, "list.html", {"products": products})


def product_detail(request: HttpRequest, id):
    product = Product.objects.get(id=id)

    return render(request, "detail.html", {"product": product})


def product_create(request: HttpRequest):

    if request.method == "POST":
        size = request.POST.get("size")
        name = request.POST.get("name")
        price = request.POST.get("price")
        release_date = request.POST.get("release_date")
        min_req = json.loads(request.POST["minimal_requirements"])

        product = Product.objects.create(
            size=size,
            name=name,
            price=price,
            release_date=release_date,
            minimal_requirements=min_req,
        )
        return redirect("product_detail", id=product.id)

    return render(request, "create.html")
