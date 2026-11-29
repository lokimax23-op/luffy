import logging

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.core import signing
from django.core.mail import send_mail
from django.db.models import Q
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CommentForm, SignUpForm, TrackForm
from .models import Like, Track

logger = logging.getLogger(__name__)


def healthz(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        return JsonResponse({"status": "ok", "database": "ok"})
    except Exception:
        logger.exception("Database health check failed")
        return JsonResponse({"status": "error", "database": "unavailable"}, status=503)


def home(request):
    query = request.GET.get("q", "").strip()
    try:
        tracks = Track.objects.select_related("owner")
        if query:
            tracks = tracks.filter(Q(title__icontains=query) | Q(artist__icontains=query))
    except Exception:
        logger.exception("Home database query failed")
        tracks = []
    return render(request, "core/home.html", {"tracks": tracks, "query": query})


def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data["email"]
            user.is_active = False
            user.save()

            token = signing.dumps({"user_id": user.pk, "email": user.email})
            verification_url = request.build_absolute_uri(f"/verify-email/{token}/")
            send_mail(
                "Verify your OwlsLives account",
                f"Open this link to verify your email: {verification_url}",
                None,
                [user.email],
                fail_silently=True,
            )
            return render(request, "registration/verification_sent.html", {"email": user.email})
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {"form": form})


def verify_email(request, token):
    try:
        payload = signing.loads(token, max_age=60 * 60 * 24 * 7)
        user = get_user_model().objects.get(pk=payload["user_id"], email__iexact=payload["email"])
    except (signing.BadSignature, get_user_model().DoesNotExist):
        return render(request, "registration/verification_failed.html", status=400)

    user.is_active = True
    user.save(update_fields=["is_active"])
    login(request, user)
    return redirect("home")


def track_detail(request, pk):
    track = get_object_or_404(Track.objects.select_related("owner"), pk=pk)
    track.views += 1
    track.save(update_fields=["views"])

    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.track = track
            comment.user = request.user
            comment.save()
            return redirect("track_detail", pk=pk)
    else:
        form = CommentForm()

    liked = request.user.is_authenticated and track.likes.filter(user=request.user).exists()
    return render(request, "core/detail.html", {"track": track, "form": form, "liked": liked})


@login_required
def upload_track(request):
    if request.method == "POST":
        form = TrackForm(request.POST, request.FILES)
        if form.is_valid():
            track = form.save(commit=False)
            track.owner = request.user
            track.save()
            return redirect("track_detail", pk=track.pk)
    else:
        form = TrackForm()
    return render(request, "core/upload.html", {"form": form})


@login_required
def toggle_like(request, pk):
    track = get_object_or_404(Track, pk=pk)
    like = Like.objects.filter(user=request.user, track=track)
    if like.exists():
        like.delete()
    else:
        Like.objects.create(user=request.user, track=track)
    return redirect("track_detail", pk=pk)
