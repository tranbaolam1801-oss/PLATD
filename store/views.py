from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    return render(request, 'store/home.html')
def header(request):
    return render(request, 'store/components/header.html')
# def product_list(request):
#     return HttpResponse("Trang sản phẩm")
# def category(request, slug):
#     return HttpResponse(f"Danh mục: {slug}")
# def search(request):
#     return HttpResponse("Trang tìm kiếm")
# def login_view(request):
#     return HttpResponse("Trang đăng nhập")
# def cart_detail(request):
#     return HttpResponse("Trang giỏ hàng")
