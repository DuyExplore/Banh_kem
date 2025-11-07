def setup_admin_customization():
    from django.contrib import admin
    admin.site.site_header = "Bánh Kem Admin"
    admin.site.site_title = "Trang quản trị tiệm Bánh Kem"
    admin.site.index_title = "Chào mừng đến trang quản lý tiệm bánh!"

# Gọi khi Django đã load app xong
try:
    setup_admin_customization()
except Exception:
    # Bỏ qua khi chạy lệnh migrate hoặc check mà app chưa sẵn sàng
    pass
