from django.conf import settings
from django.db import models
from django.conf import settings
from .competence import Competence
from .personne import Personne


class Etudiant(Personne):
<<<<<<< HEAD
    user=models.OneToOneField(
        settings.AUTH_USER_MODEL,on_delete=models.PROTECT,null=False
=======
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=False
>>>>>>> a44a65b15f9f0f33a067c3eeef366fbc963e2a31
    )
    matricule = models.CharField(max_length=20, unique=True)
    promotion = models.PositiveSmallIntegerField(
        help_text="Année de sortie, par exemple 2027."
    )
    competences = models.ManyToManyField(
        Competence, related_name="etudiants", blank=True, verbose_name="compétences"
    )

    class Meta(Personne.Meta):
        verbose_name = "étudiant"
