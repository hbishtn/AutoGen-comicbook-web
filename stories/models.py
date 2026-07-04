from django.db import models
from django.contrib.auth.models import User
class Section(models.Model):
    CHILD = 'child'
    MEN = 'men'
    WOMEN = 'women'

    SECTION_CHOICES = [
        (CHILD, 'Child'),
        (MEN, 'Men'),
        (WOMEN, 'Women'),
    ]

    name = models.CharField(max_length=20, choices=SECTION_CHOICES, unique=True)

    def __str__(self):
        return self.name


class Story(models.Model):
    title        = models.CharField(max_length=200)
    section      = models.ForeignKey(Section, on_delete=models.CASCADE, related_name='stories')
    cover_image  = models.ImageField(upload_to='covers/')       # Tile ka poster
    animated_gif = models.FileField(upload_to='animations/')    # 2-second wali animation
    description  = models.TextField(blank=True)
    created_at   = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']


class StoryPage(models.Model):
    story          = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='pages')
    page_number    = models.PositiveIntegerField()
    text           = models.TextField()
    illustration   = models.ImageField(upload_to='illustrations/', blank=True)
    animated_image = models.FileField(upload_to='page_animations/', blank=True, null=True)

    def __str__(self):
        return f"{self.story.title} — Page {self.page_number}"

    class Meta:
        ordering = ['page_number']

class Bookmark(models.Model):
    user       = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookmarks')
    story      = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='bookmarks')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'story')   # ek story ek baar hi bookmark ho

    def __str__(self):
        return f"{self.user.username} → {self.story.title}"

class ReadingHistory(models.Model):
    user       = models.ForeignKey(User, on_delete=models.CASCADE, related_name='history')
    story      = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='readers')
    last_page  = models.PositiveIntegerField(default=1)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'story')

    def __str__(self):
        return f"{self.user.username} — {self.story.title} (p{self.last_page})"
    
class StoryPage(models.Model):
    story          = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='pages')
    page_number    = models.PositiveIntegerField()
    text           = models.TextField()
    illustration   = models.ImageField(upload_to='illustrations/', blank=True, null=True)
    animated_image = models.FileField(upload_to='page_animations/', blank=True, null=True)
    audio_file     = models.FileField(upload_to='audio/', blank=True, null=True)      # ← NEW
    audio_ready    = models.BooleanField(default=False)                               # ← NEW

    def __str__(self):
        return f"{self.story.title} — Page {self.page_number}"

    class Meta:
        ordering = ['page_number']