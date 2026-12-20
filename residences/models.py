from django.db import models


class Residence(models.Model):
    code = models.CharField(max_length=20, unique=True)
    nom = models.CharField(max_length=100)
    quartier = models.CharField(max_length=100)
    adresse = models.CharField(max_length=200)
    code_postal = models.CharField(max_length=20)
    telephone = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return f"{self.nom} ({self.quartier})"


class Chambre(models.Model):
    STATUT_CHOICES = [
        ("DISPONIBLE", "Disponible"),
        ("OCCUPEE", "Occupée"),
        ("MAINTENANCE", "En maintenance"),
    ]

    residence = models.ForeignKey(
        Residence,
        on_delete=models.CASCADE,
        related_name="chambres",
    )
    numero = models.CharField(max_length=20)
    type_chambre = models.CharField(max_length=50, default="Standard")
    loyer_mensuel = models.DecimalField(max_digits=8, decimal_places=2)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="DISPONIBLE")

    class Meta:
        unique_together = ("residence", "numero")

    def __str__(self):
        return f"{self.residence.code} - Chambre {self.numero}"