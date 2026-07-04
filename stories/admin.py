from django.contrib import admin
from .models import Section, Story, StoryPage, Bookmark, ReadingHistory
from .services import generate_page_audio, generate_story_audio


# ── Admin Actions ──
def action_generate_page_audio(modeladmin, request, queryset):
    ok = 0
    for page in queryset:
        if generate_page_audio(page):
            ok += 1
    modeladmin.message_user(request, f"✅ {ok}/{queryset.count()} pages ki audio ban gayi!")

action_generate_page_audio.short_description = "🎙️ Generate ElevenLabs audio"

def action_generate_story_audio(modeladmin, request, queryset):
    total_ok = 0
    for story in queryset:
        result = generate_story_audio(story)
        total_ok += result['success']
    modeladmin.message_user(request, f"✅ {total_ok} pages ki audio generate ho gayi!")

action_generate_story_audio.short_description = "🎙️ Generate audio for ALL pages"

# ── StoryPage Admin ──
@admin.register(StoryPage)
class StoryPageAdmin(admin.ModelAdmin):
    list_display  = ['story', 'page_number', 'audio_ready']
    list_filter   = ['audio_ready', 'story__section']
    actions       = [action_generate_page_audio]


class StoryPageInline(admin.TabularInline):
    model = StoryPage
    extra = 1
    fields = ['page_number', 'text', 'illustration', 'animated_image', 'audio_file', 'audio_ready']
    readonly_fields = ['audio_ready']

@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display  = ['title', 'section', 'created_at']
    list_filter   = ['section']
    inlines       = [StoryPageInline]
    actions      = [action_generate_story_audio]


admin.site.register(Section)
admin.site.register(Bookmark)
admin.site.register(ReadingHistory)