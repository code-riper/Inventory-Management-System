from django import forms
from .models import Category, Product, Supplier, Purchase, PurchaseItem, Sale, SaleItem
from django.forms import inlineformset_factory

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields=['name', 'description']

class ProductForm(forms.ModelForm):
    class Meta:
        model=Product
        fields=['name', 'product_code', 'category', 'purchase_price', 'selling_price', 'quantity', 'minimum_stock']   

class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ['name', 'contact_person', 'phone_number', 'email', 'address']

class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = ['supplier', 'purchase_date']        
        widgets = {
            'purchase_date': forms.DateInput(attrs={'type': 'date'}),
        }


class PurchaseItemForm(forms.ModelForm):
    class Meta:
        model = PurchaseItem
        fields = ['product', 'quantity', 'unit_price']  
              

PurchaseItemFormSet = inlineformset_factory(Purchase, PurchaseItem, form=PurchaseItemForm, extra=1, can_delete=False)        

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ['customer_name', 'sale_date']

        widgets = {
            'customer_name': forms.TextInput( attrs={'class': 'form-control'}),
            'sale_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
        }


class SaleItemForm(forms.ModelForm):
    class Meta:
        model = SaleItem
        fields = ['product', 'quantity', 'unit_price']

        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'unit_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
        }

SaleItemFormSet=inlineformset_factory(Sale, SaleItem, form=SaleItemForm, extra=1, min_num=1, validate_min=True, can_delete=False)        