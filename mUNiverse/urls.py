from django.contrib import admin               
from django.urls import path, include               
from . import views
from django.conf.urls.static import static                
from django.conf import settings                

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_page, name='home'),
    path('users/', include('users.urls')),
    path('roll_call/', include('roll_call.urls')),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

from django.contrib.sitemaps.views import sitemap
from .sitemaps import StaticViewSitemap, RollCallSitemap

sitemaps = {
    "static": StaticViewSitemap,
    "roll_call": RollCallSitemap,
}

urlpatterns += [
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
]

from django.conf.urls import handler404
from django.shortcuts import render

def custom_404(request, exception):
    return render(request, "404.html", status=404)

handler404 = "mUNiverse.urls.custom_404"