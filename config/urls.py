# config/urls.py — الخريطة الجذرية لمشروع Projet_Si
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # فعّل كل سطر بعد استلام ومراجعة ملف urls.py الخاص بالتطبيق:
    # path("tableau_de_bord.urls", include("tableau_de_bord.urls")),
    # path("residences/", include("residences.urls")),
    # path("candidatures/", include("candidatures.urls")),
    # path("paiements/", include("paiements.urls")),
    # path("maintenance/", include("maintenance.urls")),
]