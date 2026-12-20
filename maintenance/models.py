from django.db import models

# Create your models here.
from django.db import models
from residences.models import Chambre


class DemandeMaintenance(models.Model):
    PRIORITE_CHOICES = [
        ("BASSE", "Basse"),
        ("MOYENNE", "Moyenne"),
        ("URGENTE", "Urgente"),
    ]
    STATUT_CHOICES = [
        ("OUVERTE", "Ouverte"),
        ("EN_COURS", "En cours"),
        ("RESOLUE", "Résolue"),
    ]

    chambre = models.ForeignKey(
        Chambre,
        on_delete=models.CASCADE,
        related_name="demandes_maintenance",
    )
    titre = models.CharField(max_length=120)
    description = models.TextField()
    priorite = models.CharField(max_length=20, choices=PRIORITE_CHOICES, default="MOYENNE")
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="OUVERTE")
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.chambre} - {self.titre} ({self.statut})"