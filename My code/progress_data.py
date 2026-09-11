import json
from pathlib import Path


PROGRESS_FILE = Path(__file__).with_name("progress.json")


DEFAULT_PROGRESS = {
    "stories_completed": 0,
    "words_learned": [],
    "reading_level": 4,
    "weekly_goal": 5,
    "streak": 0,
    "last_skill": "main idea",
    "recent_activity": [],
}


def load_progress():
    if not PROGRESS_FILE.exists():
        return DEFAULT_PROGRESS.copy()

    try:
        saved = json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return DEFAULT_PROGRESS.copy()

    progress = DEFAULT_PROGRESS.copy()
    progress.update(saved)
    progress["words_learned"] = list(dict.fromkeys(progress["words_learned"]))
    progress["recent_activity"] = progress["recent_activity"][:6]
    return progress


def save_progress(progress):
    PROGRESS_FILE.write_text(
        json.dumps(progress, indent=2),
        encoding="utf-8",
    )


def add_activity(progress, text):
    progress["recent_activity"] = [text, *progress["recent_activity"][:5]]


def record_story(title, vocabulary=None, level=None, skill=None):
    progress = load_progress()
    progress["stories_completed"] += 1

    if level is not None:
        progress["reading_level"] = int(level)

    if skill:
        progress["last_skill"] = skill

    if vocabulary:
        known_words = set(progress["words_learned"])
        known_words.update(vocabulary)
        progress["words_learned"] = sorted(known_words)

    add_activity(progress, f"Completed {title}.")
    save_progress(progress)
    return progress


def record_word(word):
    progress = load_progress()

    if word not in progress["words_learned"]:
        progress["words_learned"].append(word)
        progress["words_learned"].sort()
        add_activity(progress, f"Learned the word '{word}'.")

    save_progress(progress)
    return progress


def record_assessment(score, total, reading_level, skill="main idea"):
    progress = load_progress()
    progress["reading_level"] = int(reading_level)
    progress["last_skill"] = skill
    add_activity(progress, f"Finished assessment: {score}/{total} correct.")
    save_progress(progress)
    return progress


def update_goal(weekly_goal):
    progress = load_progress()
    progress["weekly_goal"] = int(weekly_goal)
    add_activity(progress, f"Set weekly goal to {weekly_goal} stories.")
    save_progress(progress)
    return progress
