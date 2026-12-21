from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    # فعّل كل سطر فور استلام urls.py الخاص بالتطبيق من الفريق:
    # path("", include("tableau_de_bord.urls")),
    # path("residences/", include("residences.urls")),
    # path("candidatures/", include("candidatures.urls")),
    # path("paiements/", include("paiements.urls")),
    # path("maintenance/", include("maintenance.urls")),
]