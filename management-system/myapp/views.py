from django.shortcuts import render, redirect
from .forms import CategoryForm, ProductForm, SupplierForm, PurchaseItemForm, PurchaseItemFormSet, PurchaseForm, SaleForm, SaleItemForm, SaleItemFormSet
from .models import Category, Product, Supplier, Purchase, PurchaseItem, SaleItem, Sale
from django.shortcuts import get_object_or_404
from django.db import transaction, models
from django.db.models import F
from decimal import Decimal 
from django.contrib import messages
from django.http import JsonResponse

def adding_categories(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category')
    else:
        form=CategoryForm()

    return render(request, 'category_form.html', {'form':form})        

def category_list(request):
    category=Category.objects.all()
    return render(request, 'category_list.html', {'category': category})

def update_category(request, id):
    category=get_object_or_404(Category, id=id)
    form=CategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'category_form.html', {'form': form})   

def delete_category(request, id):
    category=get_object_or_404(Category, id=id)
    category.delete()
    return redirect('category_list')

def adding_products(request):
    if request.method == 'POST':
        form=ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')      
    else:
        form=ProductForm()

    return render(request, 'product_form.html', {'form':form})       

def product_list(request):
    product=Product.objects.all()
    return render(request, 'product_list.html', {'product':product })

def update_product(request, id):
    product = get_object_or_404(Product, id=id)
    form = ProductForm(request.POST or None, instance=product)
    if form.is_valid():
        form.save()
        return redirect('product_list')

    return render(request, 'product_form.html', {'form': form})

def delete_product(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()
    return redirect('product_list')

def adding_suppliers(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('supplier_list')
    else:
        form = SupplierForm()

    return render(request, 'supplier_form.html', {'form': form})


def supplier_list(request):
    suppliers = Supplier.objects.all()
    return render(request, 'supplier_list.html', {'suppliers': suppliers})


def update_supplier(request, id):
    supplier = get_object_or_404(Supplier, id=id)
    form = SupplierForm(request.POST or None, instance=supplier)

    if form.is_valid():
        form.save()
        return redirect('supplier_list')

    return render(request, 'supplier_form.html', {'form': form})


def delete_supplier(request, id):
    supplier = get_object_or_404(Supplier, id=id)
    supplier.delete()
    return redirect('supplier_list')

def purchase_list(request):
    purchases = Purchase.objects.all()

    return render(request, 'purchase_list.html', {
        'purchases': purchases
    })

def adding_purchase(request):
    purchase = Purchase()
    purchaseForm = PurchaseForm(request.POST or None)
    purchaseItemForm=PurchaseItemFormSet(request.POST or None, instance=purchase)

    if purchaseForm.is_valid() and purchaseItemForm.is_valid():
        total_amount=Decimal('0.00')
        for item in purchaseItemForm.save(commit=False):
            total_amount+=item.quantity * item.unit_price
        purchase=purchaseForm.save(commit=False)
        purchase.total_amount = total_amount
        with transaction.atomic():
            purchase.save()
            purchaseItemForm.instance=purchase


            items = purchaseItemForm.save(commit=False)
            for item in items:
                sub_total= item.quantity * item.unit_price
                item.subtotal=sub_total
                item.product.quantity=item.product.quantity + item.quantity
                item.save()    
                item.product.save(update_fields=['quantity'])
            return redirect('purchase_list')

    return render(request, 'purchase_form.html', {
        'purchaseForm':purchaseForm,
        'purchaseItemForm':purchaseItemForm
    })    

                
def adding_sale(request):
    sale=Sale()
    sale_form=SaleForm(request.POST or None)
    sale_item_set=SaleItemFormSet(request.POST or None, instance=sale)

    if sale_form.is_valid() and sale_item_set.is_valid():
        total=Decimal('0.00')
        for item in sale_item_set.save(commit=False):
            if item.quantity > item.product.quantity:
                messages.error(request, "Requested stock greatre than quntity")
                return render(request, 'sale_form.html', {
                'sale_form': sale_form,
                'sale_item_set': sale_item_set
                })
            total+=item.quantity * item.unit_price
        sale=sale_form.save(commit=False)
        sale.total_amount=total
        with transaction.atomic():
            sale.save()
            sale_item_set.instance=sale

            product=sale_item_set.save(commit=False)

            for p in product:
                p.subtotal = p.quantity * p.unit_price
                p.product.quantity=p.product.quantity - p.quantity
                p.save()
                p.product.save(update_fields=['quantity'])
            return redirect('sale_list')

    return render(request, 'sale_form.html', { 
        'sale_form': sale_form,
        'sale_item_set': sale_item_set
          })        

def sale_list(request):
    sales = Sale.objects.select_related().all()

    return render(request, 'sale_list.html', {
        'sales': sales
    })

def dashboard(request):
    total_products = Product.objects.count()
    total_categories = Category.objects.count()
    total_suppliers = Supplier.objects.count()
    total_sales = Sale.objects.count()
    total_purchases = Purchase.objects.count()

    low_stock_products = Product.objects.filter(
        quantity__lte=models.F('minimum_stock')
    ).count()

    recent_sales = Sale.objects.order_by('-sale_date')[:5]
    recent_purchases = Purchase.objects.order_by('-purchase_date')[:5]

    context = {
        'total_products': total_products,
        'total_categories': total_categories,
        'total_suppliers': total_suppliers,
        'total_sales': total_sales,
        'total_purchases': total_purchases,
        'low_stock_products': low_stock_products,
        'recent_sales': recent_sales,
        'recent_purchases': recent_purchases,
    }

    return render(request, 'dashboard.html', context)

def health_check(request):
    return JsonResponse({
        'status': 'ok'
    })