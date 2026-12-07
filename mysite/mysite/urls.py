from django.contrib import admin
from django.urls import path, include
from blog import views as blog_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', blog_views.home, name='home'),
    path('blog/', blog_views.post_list, name='post_list'),
    path('about/', blog_views.about, name='about'),
    path('blog/create/', blog_views.post_create, name='post_create'),
    path('blog/<int:pk>/', blog_views.post_detail, name='post_detail'),
    path('blog/<int:pk>/edit/', blog_views.post_edit, name='post_edit'),
    path('blog/<int:pk>/delete/', blog_views.post_delete, name='post_delete'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/', include('accounts.urls')),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)