from django.contrib.auth.models import User
from django.db import models


class Track(models.Model):
    class MediaType(models.TextChoices):
        AUDIO = "audio", "Audio"
        VIDEO = "video", "Video"

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tracks")
    title = models.CharField(max_length=200)
    artist = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    media_type = models.CharField(max_length=5, choices=MediaType.choices, default=MediaType.AUDIO)
    media_file = models.FileField(upload_to="tracks/")
    cover = models.ImageField(upload_to="covers/", blank=True, null=True)
    views = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Playlist(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="playlists")
    name = models.CharField(max_length=160)
    description = models.TextField(blank=True)
    is_public = models.BooleanField(default=True)
    tracks = models.ManyToManyField(Track, through="PlaylistTrack", related_name="playlists")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class PlaylistTrack(models.Model):
    playlist = models.ForeignKey(Playlist, on_delete=models.CASCADE)
    track = models.ForeignKey(Track, on_delete=models.CASCADE)
    position = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["position"]
        unique_together = ("playlist", "track")


class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    track = models.ForeignKey(Track, on_delete=models.CASCADE, related_name="likes")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "track")


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    track = models.ForeignKey(Track, on_delete=models.CASCADE, related_name="comments")
    body = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
