from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('news/', views.news, name='news'),

    path('search/', views.search, name='search'),

    path('catalog/', views.catalog, name='catalog'),
    path('catalog/<slug:category_slug>/', views.category_products, name='category_products'),

    path( 'product/<slug:product_slug>/',views.product_detail,name='product_detail'),

    path('basket/', views.basket, name='basket'),
    path('basket/add/<int:product_id>/', views.add_to_basket, name='add_to_basket'),
    path('basket/', views.basket, name='basket'),
    path('basket/add/<int:product_id>/',views.add_to_basket,name='add_to_basket'),
    path('basket/increase/<int:product_id>/',views.increase_basket, name='increase_basket'),
    path('basket/decrease/<int:product_id>/', views.decrease_basket,name='decrease_basket'),
    path('basket/remove/<int:product_id>/', views.remove_from_basket,name='remove_from_basket'),

    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
]