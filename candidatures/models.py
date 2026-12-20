from django.db import models

# Create your models here.
from django.db import models
from residences.models import Chambre


class Etudiant(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=30, blank=True)
    garant_nom = models.CharField(max_length=120, blank=True)
    garant_telephone = models.CharField(max_length=30, blank=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"


class Candidature(models.Model):
    STATUT_CHOICES = [
        ("EN_ATTENTE", "En attente"),
        ("ACCEPTEE", "Acceptée"),
        ("REFUSEE", "Refusée"),
    ]

    etudiant = models.ForeignKey(
        Etudiant,
        on_delete=models.CASCADE,
        related_name="candidatures",
    )
    chambre = models.ForeignKey(
        Chambre,
        on_delete=models.CASCADE,
        related_name="candidatures",
    )
    date_debut = models.DateField()
    date_fin = models.DateField()
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="EN_ATTENTE")

    def __str__(self):
        return f"{self.etudiant} - {self.chambre} ({self.statut})"