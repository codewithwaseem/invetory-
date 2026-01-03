from django.shortcuts import render

# Create your views here.
def products(request):
    return render(request, 'products/products.html')


def add_product(request):
    return render(request, 'products/add-product.html')