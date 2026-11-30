from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('enrollment.urls', namespace='enrollment')),
    path('accounts/', include('accounts.urls', namespace='accounts')),

]
