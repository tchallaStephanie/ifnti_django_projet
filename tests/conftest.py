import datetime

import pytest
from django.contrib.auth.models import Group, Permission, User

<<<<<<< HEAD
from stages.models import Competence, Entreprise, Etudiant, Offre,TuteurEntreprise
from django.contrib.auth.models import User,Group,Permission

@pytest.fixture
def groupe_etudiant(db):
    groupe=Group.objects.create(name="Etudiants")
    groupe.permissions.set(
        [Permission.objects.get(codename="add_candidature")]
    )
    return groupe



@pytest.fixture
def groupe_tuteurs(db):
    groupe=Group.objects.create(name="Tuteurs")
    groupe.permissions.set(
        [Permission.objects.get(codename="update_candidature")]
    )
    return groupe
=======
from stages.models import Competence, Entreprise, Etudiant, Offre, TuteurEntreprise
>>>>>>> a44a65b15f9f0f33a067c3eeef366fbc963e2a31


@pytest.fixture
def groupe_etudiant(db) -> Group:
    groupe = Group.objects.create(name="etudiants")
    groupe.permissions.set([Permission.objects.get(codename="add_candidature")])
    groupe.save()
    return groupe


@pytest.fixture
def groupe_tuteur(db) -> Group:
    groupe = Group.objects.create(name="tuteurs")
    groupe.permissions.set(
        Permission.objects.filter(codename__in=["change_candidature", "add_offre"])
    )
    groupe.save()
    return groupe


@pytest.fixture
def entreprise(db) -> Entreprise:
    entreprise = Entreprise.objects.create(
        nom="Sokodé Numérique",
        ville="Sokodé",
        secteur="Services informatiques",
        contact="contact@sokode-numerique.example",
    )
    entreprise.save()
    return entreprise


    
@pytest.fixture
def offre(entreprise) -> Offre:
    offre = Offre.objects.create(
        entreprise=entreprise,
        titre="Développeur Django junior",
        description="Stage de fin d'études.",
        date_debut=datetime.date(2027, 4, 5),
        date_fin=datetime.date(2027, 6, 25),
        nb_places=2,
    )
    offre.competences.add(Competence.objects.create(libelle="Django"))
    offre.save()
    return offre


@pytest.fixture
def etudiants(db, groupe_etudiant):
    etudiants = []
    for numero, (prenom, nom, sexe) in enumerate(
        [
            ("Afi", "Mensah", "F"),
            ("Kodjo", "Agbeko", "M"),
            ("Yawa", "Tchalla", "F"),
        ]
    ):
        etudiants.append(
            Etudiant.objects.create(
                user=User.objects.create_user(username=f"IF--{numero:03}"),
                nom=nom,
                prenom=prenom,
                sexe=sexe,
                date_naissance=datetime.date(2004, 1, 1),
                email=f"{prenom.lower()}@ifnti.example",
                matricule=f"IF-{numero:03}",
                promotion=2027,
            )
        )

    groupe_etudiant.user_set.set(etudiant.user for etudiant in etudiants)
    return etudiants
       
        
    




@pytest.fixture
def tuteur(entreprise):
    tuteur= TuteurEntreprise(
        user=User.objects.create_user(username="tuteur"),
        entreprise=entreprise,
        nom="Kossi",
        prenom="Kouadio",
        sexe="M",
        date_naissance=datetime.date(1980, 1, 1),
        email="tuteur@entreprise.example",
    )
    tuteur.save()
    return tuteur

@pytest.fixture
def tuteur_concurrent(db):
    user = User.objects.create_user(username="tuteur")
    user.groups.add(groupe_tuteurs)
    entreprise_concurrente=Entreprise.objects.create(
        nom="Atakpamé Numérique",
        ville="Atakpamé",
        secteur="Services informatiques",
        contact="contact@atakpame-numerique.example",
    )
    tuteur_entreprise= TuteurEntreprise(
        user=user,
        entreprise=entreprise_concurrente,
        nom="Tuteur",
        prenom="Abla",
        sexe="F",
        date_naissance=datetime.date(1980, 1, 1),
        email="abla@entreprise_concurrente.example",
    )    
    groupe_tuteurs.set(tuteur_entreprise)
