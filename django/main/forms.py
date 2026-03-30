from django import forms
from .models import Event, Club, User

class ClubEditForm(forms.ModelForm):
    class Meta:
        model = Club
        fields = [
            "description",
            "meeting_time",
            "location",
            "instagram",
            "website",
            "club_image",
            "logo_image",
        ]

class EventForm(forms.ModelForm):

    class Meta:
        model = Event
        fields = [
            "title",
            "description",
            "date",
            "time",
            "location",
            "image",

        ]

class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "birthday",
            "year",
            "school",
            "profile_image",
        ]