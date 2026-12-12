# Create your views here.


from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http.request import HttpRequest
from django.shortcuts import redirect, render

# from category.forms import ProductModelForm
from category.models import Product


def product_list(request: HttpRequest):
    products = Product.objects.filter().prefetch_related("product_versions")

    price_order = request.GET.get("price_order")

    if price_order:
        if price_order == "gte":
            products = products.order_by("product_versions__price")
        else:
            products = products.order_by("-product__versions__price")
    price_min = request.GET.get("price_min")
    price_max = request.GET.get("price_max")
    if price_min:
        products = products.filter(product_versions__price__gte=price_min)

    if price_max:
        products = products.filter(product_versions__price__lte=price_max)

    search = request.GET.get("search")

    if search:
        products = products.filter(name__icontains=search)

    return render(request, "list.html", {"products": products})


def product_detail(request: HttpRequest, id):
    product = Product.objects.get(id=id)

    return render(request, "detail.html", {"product": product})


# @login_required
# def product_create(request: HttpRequest):
#     if not request.user.is_staff:
#         return redirect("product_list")

#     form = ProductModelForm()
#     if request.method == "POST":
#         form = ProductModelForm(request.POST, request.FILES)

#         if form.is_valid():
#             form.save()
#             return redirect("product_detail", id=form.instance.id)
#     return render(request, "create.html", context={"form": form})


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("/")

    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})


# @login_required
# def edit_product(request: HttpRequest, id):

#     if not request.user.is_staff:
#         return redirect("product_list")
#     instance = Product.objects.get(id=id)

#     if request.method == "POST":
#         form = ProductModelForm(request.POST, request.FILES, instance=instance)

#         if form.is_valid():
#             form.save()
#             return redirect("product_detail", id=instance.id)
#     else:
#         form = ProductModelForm(instance=instance)

#     return render(request, "edit.html", {"form": form})


@login_required
def delete_product(request: HttpRequest, id):
    if not request.user.is_staff:
        return redirect("product_list")

    instance = Product.objects.get(id=id)

    if request.method == "POST":
        instance.delete()

        return redirect("product_list")

    return render(request, "delete.html", {"product": instance})
