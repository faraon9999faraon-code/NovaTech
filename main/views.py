from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

# main/context_processors.py






def index(request):
    featured_products = Product.objects.filter(
        is_available=True,
        is_featured=True
    )

    new_products = Product.objects.filter(
        is_available=True
    ).order_by('-created_at')[:8]

    return render(request, 'main/index.html', {
        'featured_products': featured_products,
        'new_products': new_products,
    })



def about(request):
    return render(request, 'main/about.html')

def contact(request):
    return render(request, 'main/contact.html')

def news(request):
    return render(request, 'main/news.html')


def search(request):
    query = request.GET.get('q', '')

    products = Product.objects.filter(
        name__icontains=query
    )

    return render(request, 'main/search.html', {
        'products': products,
        'query': query
    })

def catalog(request):
    products = Product.objects.filter(is_available=True)

    return render(request, 'main/catalog.html', {
        'products': products
    })

def category_products(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug
    )

    products = Product.objects.filter(
        category=category,
        is_available=True
    )

    return render(request, 'main/catalog.html', {
        'products': products,
        'category': category
    })

def product_detail(request, product_slug):
    product = get_object_or_404(
        Product,
        slug=product_slug
    )

    return render(request, 'main/product_detail.html', {
        'product': product
    })

def add_to_basket(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    basket = request.session.get('basket', {})

    product_id = str(product.id)

    if product_id in basket:
        basket[product_id] += 1
    else:
        basket[product_id] = 1

    request.session['basket'] = basket

    return redirect('basket')

def basket(request):
    basket = request.session.get('basket', {})

    products = []
    total_price = 0

    for product_id, quantity in basket.items():

        product = get_object_or_404(
            Product,
            id=product_id
        )

        item_total = product.price * quantity

        total_price += item_total

        products.append({
            'product': product,
            'quantity': quantity,
            'total': item_total
        })

    return render(request, 'main/basket.html', {
        'products': products,
        'total_price': total_price
    })

def increase_basket(request, product_id):
    basket = request.session.get('basket', {})

    product_id = str(product_id)

    if product_id in basket:
        basket[product_id] += 1

    request.session['basket'] = basket

    return redirect('basket')


def decrease_basket(request, product_id):
    basket = request.session.get('basket', {})

    product_id = str(product_id)

    if product_id in basket:
        basket[product_id] -= 1

        if basket[product_id] <= 0:
            del basket[product_id]

    request.session['basket'] = basket

    return redirect('basket')


def remove_from_basket(request, product_id):
    basket = request.session.get('basket', {})

    product_id = str(product_id)

    if product_id in basket:
        del basket[product_id]

    request.session['basket'] = basket

    return redirect('basket')

def category_products(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug
    )

    products = Product.objects.filter(
        category=category,
        is_available=True
    )

    return render(request, 'main/category.html', {
        'category': category,
        'products': products
    })



def register_user(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'main/register.html', {
        'form': form
    })


def login_user(request):

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'main/login.html', {
        'form': form
    })


def logout_user(request):

    logout(request)

    return redirect('home')