from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'index.html')


def list_products(request):
    """_summary_
    returns product list page
    Args:
        request(_type_):_description_
    
    Returns:
        _type_:description
    """
    return render(request, 'products.html')


