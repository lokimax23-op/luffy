from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CommentForm, SignUpForm, TrackForm
from .models import Like, Track


def healthz(request):
    return JsonResponse({"status": "ok"})


def home(request):
    query = request.GET.get("q", "").strip()
    tracks = Track.objects.select_related("owner")
    if query:
        tracks = tracks.filter(Q(title__icontains=query) | Q(artist__icontains=query))
    return render(request, "core/home.html", {"tracks": tracks, "query": query})


def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {"form": form})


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
