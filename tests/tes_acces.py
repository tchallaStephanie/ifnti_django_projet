from django.urls import reverse
from stages.models import Candidature
from django.test import Client

def test_anonyme_est_renvoyé_à_la_connexion(client,offre,etudiants):
    response=client.post(
        reverse("stages:candidater",args=[offre.pk])
    )

    assert response.status_code==302
    assert response.headers["Location"].startswith("/accounts/login")
    assert not Candidature.objects.exists()




def test_un_etudiant_candidate_en_son_propre_nom(client,offre,etudiants):
    etudiant=etudiants[0]
    client.force_login(etudiant.user)
    response=client.post(
        reverse("stages:candidater",args=[offre.pk])
    )

    assert Candidature.objects.get().etudiant==etudiant


from django.test import Client

def test_un_tuteur_ne_peut_pas_candidater(client,offre,tuteur):
    client.force_login(tuteur.user)
    response=client.post(
        reverse("stages:candidater",args=[offre.pk])
    )



def test_un_tuteur_peut_approuver_une_candidature(client,tuteur,etudiants,offre):
    candidature=Candidature.objects.create(
        etudiant=etudiants[0],
        offre=offre,
    )
    client.force_login(tuteur.user)
    response=client.post(
        reverse("stages:changer_statut_candidature",args=[candidature.pk]),
        {"statut": "retenue"}
    )

    assert response.status_code==302



def test_un_tuteur_concurrent_ne_peut_pas_approuver_une_candidature(client,tuteur_concurrent,etudiants,offre):
    candidature=Candidature.objects.create(
        etudiant=etudiants[0],
        offre=offre,
    )
    client.force_login(tuteur_concurrent.user)
    response=client.post(
        reverse("stages:changer_statut_candidature",args=[candidature.pk]),
        {"statut": "retenue"}
    )

    assert response.status_code==404





def test_un_utilisateur_non_connecte_provoque_une_erreur_500(client,etudiants, offre):
    candidature = Candidature.objects.create(
        etudiant=etudiants[0],
        offre=offre,
    )

    response = client.post(
        reverse("stages:changer_statut_candidature", args=[candidature.pk]),
        {"statut": "retenue"}
    )

    assert response.status_code == 302
    assert response.headers["Location"].startswith("/accounts/login")





def test_un_etudiant_connecte_alors_qu_il_ne_pas_changer_statut_d_une_candidature(client, etudiants, offre):
    candidature=Candidature.objects.create(
        etudiant=etudiants[0],
        offre=offre,
    )
    client.force_login(etudiants[0].user)
    response=client.post(add_candidature,
        reverse(
            "stages:changer_statut_candidature",
            args=[candidature.pk]),
            {"statut":"retenue"}
    )
    
    assert response.status_code==403
    candidature.refresh_from_db()
    assert candidature.statut==Candidature.Statut.DEPOSEE