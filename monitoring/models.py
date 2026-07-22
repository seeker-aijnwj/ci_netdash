from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Enterprise(models.Model):
    """Représente le client SaaS (Banque Atlantique, Hotel Hilton, Hopital Central)"""
    name = models.CharField(max_length=100, unique=True, verbose_name='Nom de l\'entreprise')
    industry = models.CharField(max_length=50, choices=[
        ('hotel', 'Hôtellerie'),
        ('bank', 'Banque / Finance'),
        ('hospital', 'Santé / Hôpital'),
        ('other', 'Autre Secteur'),
    ], default='other')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Equipment(models.Model):
    "Représente un équipement réseau universel"
    STATUS_CHOICES = ([
        ('up', 'En ligne'),
        ('down', 'Hors ligne'),
        ('unknown', 'Inconnu'),
    ])

    enterprise = models.ForeignKey(Enterprise, on_delete=models.CASCADE, related_name='equipments')
    name = models.CharField(max_length=100, verbose_name='Nom de l\'equipment')
    ip_address = models.GenericIPAddressField(unique=True, verbose_name='IP address')
    location = models.CharField(max_length=100, help_text='Local technique, Sous-sol 3, Bureau technique')
    status = models.CharField(choices=STATUS_CHOICES, default='unknown', max_length=10, verbose_name='Status')
    last_seen = models.DateTimeField(null=True, blank=True, verbose_name='Dernière réponse')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.ip_address}) - {self.enterprise.name}"

class PingLog(models.Model):
    "Historique des pannes pour générer des rapports de disponibilité (SLA)"
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name='logs')
    timestamp = models.DateTimeField(auto_now_add=True)
    is_up = models.BooleanField(default=False)
    response_time = models.FloatField(default=0.0, help_text="Temps de réponse en millisecondes")

    def __str__(self):
        status = 'En ligne' if self.is_up else 'Hors ligne'
        return f"{self.equipment.name} - {status} à {self.timestamp}"
