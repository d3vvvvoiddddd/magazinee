from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib import messages

from .models import Category, Product, Order, OrderItem
from .forms import OrderCreateForm, UserRegisterForm, UserLoginForm
from .cart import Cart

def product_list(request):
    """
    Каталог товаров с поиском, фильтрацией и сортировкой.
    """
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    cart = Cart(request)

    # Поиск
    query = request.GET.get('q', '').strip()
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))

    # Фильтрация по категории
    category_slug = request.GET.get('category')
    selected_category = None
    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=selected_category)

    # Фильтрация по цене
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        try:
            products = products.filter(price__gte=float(min_price))
        except ValueError:
            pass
    if max_price:
        try:
            products = products.filter(price__lte=float(max_price))
        except ValueError:
            pass

    # Сортировка
    sort_by = request.GET.get('sort_by', 'newest')
    if sort_by == 'price_asc':
        products = products.order_by('price')
    elif sort_by == 'price_desc':
        products = products.order_by('-price')
    elif sort_by == 'name_asc':
        products = products.order_by('name')
    elif sort_by == 'newest':
        products = products.order_by('-created')

    context = {
        'categories': categories,
        'products': products,
        'selected_category': selected_category,
        'query': query,
        'min_price': min_price,
        'max_price': max_price,
        'sort_by': sort_by,
        'cart': cart,
    }
    return render(request, 'shop/catalog.html', context)


def product_detail(request, id, slug):
    """
    Детальная страница товара.
    """
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    cart = Cart(request)
    # Похожие товары (из той же категории, исключая текущий)
    related_products = Product.objects.filter(category=product.category, available=True).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
        'cart': cart,
    }
    return render(request, 'shop/detail.html', context)


@require_POST
def cart_add(request, product_id):
    """
    Добавление товара в корзину.
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    override = request.POST.get('override') == 'True'
    cart.add(product=product, quantity=quantity, override_quantity=override)
    messages.success(request, f'Товар "{product.name}" добавлен в корзину!')
    
    # Возвращаемся на страницу откуда пришел пользователь или в каталог
    return redirect(request.META.get('HTTP_REFERER', 'shop:product_list'))


def cart_remove(request, product_id):
    """
    Удаление товара из корзины.
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.info(request, f'Товар "{product.name}" удален из корзины.')
    return redirect('shop:cart_detail')


def cart_detail(request):
    """
    Отображение корзины.
    """
    cart = Cart(request)
    return render(request, 'shop/cart.html', {'cart': cart})


def order_create(request):
    """
    Оформление заказа.
    """
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, 'Ваша корзина пуста. Нечего оформлять!')
        return redirect('shop:product_list')

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            if request.user.is_authenticated:
                order.user = request.user
            order.save()
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
            # Очистка корзины
            cart.clear()
            # Передача заказа в шаблон успешного оформления
            return render(request, 'shop/order_created.html', {'order': order})
    else:
        # Предзаполнение полей, если пользователь авторизован
        initial_data = {}
        if request.user.is_authenticated:
            initial_data = {
                'first_name': request.user.first_name or request.user.username,
                'last_name': request.user.last_name,
                'email': request.user.email,
            }
        form = OrderCreateForm(initial=initial_data)
        
    return render(request, 'shop/order_checkout.html', {'cart': cart, 'form': form})


@login_required
def user_orders(request):
    """
    Список заказов текущего пользователя.
    """
    orders = Order.objects.filter(user=request.user).order_by('-created')
    return render(request, 'shop/orders.html', {'orders': orders})


def user_register(request):
    """
    Регистрация пользователя.
    """
    if request.user.is_authenticated:
        return redirect('shop:product_list')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Вы успешно зарегистрировались под именем {user.username}!')
            return redirect('shop:product_list')
    else:
        form = UserRegisterForm()
    return render(request, 'shop/register.html', {'form': form})


def user_login(request):
    """
    Авторизация пользователя.
    """
    if request.user.is_authenticated:
        return redirect('shop:product_list')

    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Добро пожаловать назад, {user.username}!')
            
            # Редирект на следующую страницу (если была перехвачена login_required) или главную
            next_page = request.GET.get('next')
            if next_page:
                return redirect(next_page)
            return redirect('shop:product_list')
        else:
            messages.error(request, 'Неверное имя пользователя или пароль.')
    else:
        form = UserLoginForm()
    return render(request, 'shop/login.html', {'form': form})


def user_logout(request):
    """
    Выход из системы.
    """
    logout(request)
    messages.info(request, 'Вы успешно вышли из аккаунта.')
    return redirect('shop:product_list')




