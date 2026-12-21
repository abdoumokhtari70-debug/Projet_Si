from django.contrib import admin
from .models import DemandeMaintenance

@admin.register(DemandeMaintenance)
class DemandeMaintenanceAdmin(admin.ModelAdmin):
    list_display = ("id", "chambre", "titre", "priorite", "statut", "date_creation")
    list_filter = ("priorite", "statut", "date_creation")
    search_fields = ("titre", "description", "chambre__numero")