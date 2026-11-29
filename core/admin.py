from django.contrib import admin
from .models import Comment, Like, Playlist, PlaylistTrack, Track

admin.site.register(Track)
admin.site.register(Playlist)
admin.site.register(PlaylistTrack)
admin.site.register(Like)
admin.site.register(Comment)
