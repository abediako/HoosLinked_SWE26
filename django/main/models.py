from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify

def profile_image_upload_path(instance, filename):
    user_id = instance.id or "user"
    return f"profiles/{user_id}/{filename}"


def club_image_upload_path(instance, filename):
    club_slug = instance.slug or "club"
    return f"clubs/{club_slug}/{filename}"


def club_logo_upload_path(instance, filename):
    club_slug = instance.slug or "club"
    return f"clubs/{club_slug}/logos/{filename}"


def event_image_upload_path(instance, filename):
    club_slug = instance.club.slug if instance.club_id and instance.club.slug else "club"
    return f"events/{club_slug}/{filename}"

class User(AbstractUser):
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    profile_slug = models.SlugField(unique=True, blank=True)

    YEAR_CHOICES = [
        ('1', '1st year'),
        ('2', '2nd year'),
        ('3', '3rd year'),
        ('4', '4th year'),]

    SCHOOL_CHOICES = [
        ('engineering', 'School of Engineering and Applied Science'),
        ('cas', 'College of Arts and Sciences'),
        ('commerce', 'McIntire School of Commerce'),
        ('architecture', 'School of Architecture'),
        ('education', 'School of Education and Human Development'),
        ('nursing', 'School of Nursing'),
        ('batten', 'Batten School of Leadership and Public Policy'),
    ]

    age = models.PositiveIntegerField(default=0)
    birthday = models.DateField(null=True, blank=True)
    year = models.CharField(max_length = 1, choices = YEAR_CHOICES, blank=True, null=True)
    school = models.CharField(max_length = 50, choices = SCHOOL_CHOICES, blank=True, null=True)
    profile_image = models.ImageField(upload_to=profile_image_upload_path, blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.profile_slug:
            self.profile_slug = slugify(self.username)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return str(self.username)


class Club(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    slug = models.SlugField(unique=True, blank=True)
    meeting_time = models.CharField(max_length=200, blank=True)
    location = models.CharField(max_length=200, blank=True)
    instagram = models.URLField(blank=True)
    website = models.URLField(blank=True)
    club_image = models.ImageField(upload_to=club_image_upload_path, blank=True, null=True)
    logo_image = models.ImageField(upload_to=club_logo_upload_path, blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return str(self.name)


class Membership(models.Model):
    EXECUTIVE = 'executive'
    MEMBER = 'member'
    ROLE_CHOICES = [
        (EXECUTIVE, 'Executive'),
        (MEMBER, 'General Member'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='memberships')
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='memberships')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=MEMBER)

    class Meta:
        unique_together = ('user', 'club')

    def __str__(self) -> str:
        return f"{self.user} - {self.club} ({self.role})"

#basic event setup - to be edited
class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=200)
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='events')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to=event_image_upload_path, blank=True, null=True)

    def __str__(self) -> str:
        return str(self.title)

class Forum(models.Model):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='forums')

    def __str__(self):
        return f"Forum for {self.club.name}"

class ForumThread(models.Model):
    forum = models.ForeignKey(Forum, on_delete=models.CASCADE, related_name='threads')
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='liked_threads', blank=True)

    def __str__(self) -> str:
        return str(self.title)

class ForumReply(models.Model):
    thread = models.ForeignKey(ForumThread, on_delete=models.CASCADE, related_name='replies')
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='liked_replies', blank=True)

    def __str__(self):
        return f"Reply by {self.author} on {self.thread}"