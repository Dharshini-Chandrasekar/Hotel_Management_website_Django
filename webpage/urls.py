
from django.urls import path
from . import views
from .views import contact_view

urlpatterns = [
    path('', views.home, name='home'),
    path('book-table/', views.book_table, name='book_table'), 
    path('about/',views.about, name='about'), 
    path('menu/', views.menu, name='menu'),
    path('indian/', views.indian, name='indian'),
    path('chinese/',views.chinese, name='chinese'),
    path('italian/',views.italian, name='italian'),
    path('japanese/',views.japanese, name='japanese'),
    path('spanish/',views.spanish, name='spanish'),
    path('mexican/', views.mexican, name='mexican'),
    path('all_cuisine/',views.all_cuisine, name='all_cuisine'), 
    path('add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('confirm/', views.confirm_order, name='confirm'),
    path('account/', views.account_view, name='account'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('cart/', views.cart_view, name='cart'),
    path('logout/', views.logout_view, name='logout'),
    path('search-cuisine/', views.cuisine_redirect, name='cuisine_redirect'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('contact/', contact_view, name='contact'),
]




