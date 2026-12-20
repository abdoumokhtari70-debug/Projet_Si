from django.db import models

# Create your models here.
from django.db import models
from candidatures.models import Candidature


class Paiement(models.Model):
    TYPE_CHOICES = [
        ("CAUTION", "Caution (Dépôt de garantie)"),
        ("LOYER", "Loyer"),
        ("FRAIS", "Frais de dossier"),
    ]
    STATUT_CHOICES = [
        ("EN_ATTENTE", "En attente"),
        ("PARTIEL", "Paiement partiel"),
        ("PAYE", "Payé"),
    ]

    candidature = models.ForeignKey(
        Candidature,
        on_delete=models.CASCADE,
        related_name="paiements",
    )
    type_paiement = models.CharField(max_length=20, choices=TYPE_CHOICES, default="LOYER")
    montant = models.DecimalField(max_digits=8, decimal_places=2)
    date_echeance = models.DateField()
    date_paiement = models.DateField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="EN_ATTENTE")

    def __str__(self):
        return f"{self.candidature.etudiant} - {self.montant} ({self.statut})"