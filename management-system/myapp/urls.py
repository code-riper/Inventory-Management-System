from django.urls import path
from . import views

urlpatterns=[
    path('category/', views.adding_categories, name='category'),
    path('category_list/', views.category_list, name='category_list'),
    path('category/update/<int:id>/', views.update_category, name='update_category'),
    path('category/delete/<int:id>/', views.delete_category, name='delete_category'),
    path('products/', views.adding_products, name='products'),
    path('product_list/', views.product_list, name='product_list'),
    path('products/update/<int:id>/', views.update_product, name='update_product'),
    path('products/delete/<int:id>/', views.delete_product, name='delete_product'),
    path('supplier/create/', views.adding_suppliers, name='supplier_create'),
    path('supplier/list/', views.supplier_list, name='supplier_list'),
    path('supplier/update/<int:id>/', views.update_supplier, name='update_supplier'),
    path('supplier/delete/<int:id>/', views.delete_supplier, name='delete_supplier'),
    path('purchase/create/', views.adding_purchase, name='purchase_create'),
    path('purchases/', views.purchase_list, name='purchase_list'),
    path('sales/', views.sale_list, name='sale_list'),
    path('sales/create/', views.adding_sale, name='sale_create'),
    path('', views.dashboard, name='dashboard'),
]