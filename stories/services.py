import requests
from django.conf import settings
from django.core.files.base import ContentFile


def generate_audio_from_text(text: str) -> bytes:
    """ElevenLabs API call — text se MP3 bytes banao"""

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{settings.ELEVENLABS_VOICE_ID}"

    headers = {
        "Accept":       "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key":   settings.ELEVENLABS_API_KEY,
    }

    payload = {
        "text":     text,
        "model_id": "eleven_multilingual_v2",   # Hindi support ke liye
        "voice_settings": {
            "stability":        0.4,   # Thodi variation — natural lagti hai
            "similarity_boost": 0.80,
            "style":            0.60,  # Emotion level — zyada = zyada emotion
            "use_speaker_boost": True,
        }
    }

    response = requests.post(url, json=payload, headers=headers, timeout=30)

    if response.status_code == 200:
        return response.content   # MP3 bytes
    else:
        raise Exception(f"ElevenLabs Error {response.status_code}: {response.text}")


def generate_page_audio(page) -> bool:
    """Ek StoryPage ki audio generate karo aur save karo"""

    if not page.text or not settings.ELEVENLABS_API_KEY:
        return False

    try:
        print(f"🎙️ Audio generate ho rahi hai — {page.story.title} Page {page.page_number}")
        audio_bytes = generate_audio_from_text(page.text)

        filename = f"story_{page.story.id}_page_{page.page_number}.mp3"
        page.audio_file.save(filename, ContentFile(audio_bytes), save=False)
        page.audio_ready = True
        page.save(update_fields=['audio_file', 'audio_ready'])

        print(f"✅ Done — {filename}")
        return True

    except Exception as e:
        print(f"❌ Audio generation failed: {e}")
        return False


def generate_story_audio(story) -> dict:
    """Poori story ke sabhi pages ki audio generate karo"""

    pages   = story.pages.all().order_by('page_number')
    success = 0
    failed  = 0

    for page in pages:
        if generate_page_audio(page):
            success += 1
        else:
            failed += 1

    return {'success': success, 'failed': failed, 'total': pages.count()}