<<<<<<< HEAD
from django.http import HttpRequest, HttpResponse,HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render,Http404
from django.contrib.auth.decorators import login_required,permission_required
=======
from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

>>>>>>> a44a65b15f9f0f33a067c3eeef366fbc963e2a31
from ..forms import CandidatureForm, StatutCandidatureForm
from ..models import Candidature, Etudiant, Offre


@login_required
<<<<<<< HEAD
@permission_required("stages.add_candidature",raise_exception=True)
def candidater(
    request: HttpRequest,
    offre_id: int,
) -> HttpResponse:
=======
@permission_required("stages.add_candidature", raise_exception=True)
def candidater(request: HttpRequest, offre_id: int) -> HttpResponse:
>>>>>>> a44a65b15f9f0f33a067c3eeef366fbc963e2a31
    etudiant = get_object_or_404(Etudiant, user=request.user)
    offre = get_object_or_404(Offre, pk=offre_id)

    if request.method == "POST":
        form = CandidatureForm(request.POST)
        if form.is_valid():
            candidature = form.save(commit=False)
            candidature.offre = offre
            candidature.etudiant = etudiant
            candidature.save()

            return redirect("stages:detail_offre", offre.pk)

    else:
        form = CandidatureForm()

    return render(
        request,
        "stages/candidature.html",
        {"offre": offre, "etudiant": etudiant, "form": form},
    )

<<<<<<< HEAD
@login_required
@permission_required("stages:update_candidature",raise_exception=True)
=======

@login_required
@permission_required("stages.change_candidature", raise_exception=True)
>>>>>>> a44a65b15f9f0f33a067c3eeef366fbc963e2a31
def changer_statut_candidature(
    request: HttpRequest,
    candidature_id: int,
) -> HttpResponse:
<<<<<<< HEAD
    user=request.user
    candidature = get_object_or_404(
            Candidature,
            pk=candidature_id,
            offre__entreprise__tuteurs__user=user
            )
   
=======
    user = request.user
    candidature = get_object_or_404(
        Candidature,
        pk=candidature_id,
        offre__entreprise__tuteurs__user=user,
    )

>>>>>>> a44a65b15f9f0f33a067c3eeef366fbc963e2a31
    if request.method != "POST":
        return redirect("stages:detail_offre", candidature.offre_id)

    form = StatutCandidatureForm(request.POST, instance=candidature)

    if form.is_valid():
        form.save()

    return redirect("stages:detail_offre", candidature.offre_id)
