from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views  # ✅ thêm dòng này
from . import views  # nếu bạn chưa có thì thêm để gọi admin_dashboard

urlpatterns = [
    path('admin/', admin.site.urls),

    # ✅ login/logout mặc định
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='/accounts/login/'), name='logout'),

    # ✅ app accounts của bạn (nếu có thêm URL riêng)
    path('accounts/', include('accounts.urls')),

    # ✅ trang chính và admin dashboard
    path('', include('products.urls')),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
