import json
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Section, Story, Bookmark, ReadingHistory
from django.http import JsonResponse
from django.views.decorators.http import require_POST
def get_url(field):
    try:
        return field.url if field and field.name else ''
    except Exception:
        return ''

def build_stories_json(stories):
    result = []
    section_map = {'child': 'children', 'men': 'men', 'women': 'women'}
    for story in stories:
        pages_data = []
        for page in story.pages.all().order_by('page_number'):
            pages_data.append({
                'number':        page.page_number,
                'text':          page.text,
                'illustration':  get_url(page.illustration),
                'animated_image': get_url(page.animated_image),
            })
        result.append({
            'id':          story.id,
            'section':     section_map.get(story.section.name, story.section.name),
            'title':       story.title,
            'description': story.description,
            'cover':       get_url(story.cover_image),
            'animated':    get_url(story.animated_gif),
            'pages':       pages_data,
        })
    return json.dumps(result, ensure_ascii=False)


def home(request):
    all_stories = Story.objects.select_related('section').prefetch_related('pages').all()
    return render(request, 'stories/home.html', {
        'stories_json':   build_stories_json(all_stories),
        'stories_count':  all_stories.count(),
        'active_section': 'all',
    })

def section_view(request, section_name):
    all_stories = Story.objects.select_related('section').prefetch_related('pages').all()
    section_map = {'child': 'children', 'men': 'men', 'women': 'women'}
    return render(request, 'stories/home.html', {
        'stories_json':   build_stories_json(all_stories),
        'stories_count':  all_stories.count(),
        'active_section': section_map.get(section_name, 'all'),
    })

def story_view(request, story_id):
    story = get_object_or_404(Story, id=story_id)
    pages = story.pages.all().order_by('page_number')
    if request.user.is_authenticated:
        ReadingHistory.objects.update_or_create(
            user=request.user, story=story,
            defaults={'last_page': 1}
        )

    is_bookmarked = False
    if request.user.is_authenticated:
        is_bookmarked = Bookmark.objects.filter(
            user=request.user, story=story
        ).exists()

    return render(request, 'stories/story.html', {
        'story':         story,
        'pages':         pages,
        'is_bookmarked': is_bookmarked,
    })

# ── AJAX — Bookmark toggle ──
@require_POST
@login_required
def toggle_bookmark(request, story_id):
    story    = get_object_or_404(Story, id=story_id)
    bookmark = Bookmark.objects.filter(user=request.user, story=story)

    if bookmark.exists():
        bookmark.delete()
        return JsonResponse({'bookmarked': False, 'msg': 'Bookmark hata diya'})
    else:
        Bookmark.objects.create(user=request.user, story=story)
        return JsonResponse({'bookmarked': True, 'msg': 'Bookmark ho gaya! 🔖'})

# ── Profile Page ──
@login_required
def profile_view(request):
    bookmarks = Bookmark.objects.filter(
        user=request.user
    ).select_related('story__section').order_by('-created_at')

    history = ReadingHistory.objects.filter(
        user=request.user
    ).select_related('story__section').order_by('-updated_at')[:10]

    return render(request, 'users/profile.html', {
        'bookmarks': bookmarks,
        'history':   history,
    })