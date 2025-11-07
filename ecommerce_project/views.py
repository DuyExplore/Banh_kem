from django.shortcuts import render
from products.models import Product

def admin_dashboard(request):
    # ví dụ: thống kê tổng số sản phẩm
    total_products = Product.objects.count()
    products = Product.objects.all()
    return render(request, 'admin/dashboard.html', {
        'total_products': total_products,
        'products': products
    })
