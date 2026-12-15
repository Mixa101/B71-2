# Create your views here.


import json

from django.shortcuts import redirect, render
from django.views import View
from django.views.generic import DetailView, ListView

from category.models import Product


class ProductService:
    _model = Product

    def get(self, id):
        return self._model.objects.get(id=id)

    def get_list(self, **kwargs):
        products = Product.objects.filter()
        price_order = kwargs.get("price_order")
        if price_order:
            if price_order == "gte":
                products = products.order_by("price")
            else:
                products = products.order_by("-price")
        price_min = kwargs.get("price_min", None)
        price_max = kwargs.get("price_max", None)
        if price_min:
            products = products.filter(price__gte=price_min)

        if price_max:
            products = products.filter(price__lte=price_max)
        search = kwargs.get("search")
        if search:
            products = products.filter(name__icontains=search)

        return products


class ProductListView(ListView):
    model = Product
    template_name = "list.html"
    context_object_name = "products"
    paginate_by = 5


class ProductDetailView(DetailView):
    model = Product
    template_name = "detail.html"


class ProductCreateView(View):
    def post(self, request):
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

    def get(self, request):
        return render(request, "create.html")
