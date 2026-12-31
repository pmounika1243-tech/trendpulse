import os
import json
import time
from datetime import datetime
import requests

# Configuration
TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"
HEADERS = {"User-Agent": "TrendPulse/1.0"}

CATEGORIES = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"],
}

MAX_PER_CATEGORY = 25


def fetch_top_story_ids(limit=500):
    """Fetch the top story IDs from HackerNews."""
    try:
        response = requests.get(TOP_STORIES_URL, headers=HEADERS, timeout=10)
        response.raise_for_status()
        story_ids = response.json()
        return story_ids[:limit]
    except requests.RequestException as e:
        print(f"Error fetching top stories: {e}")
        return []


def fetch_story_details(story_id):
    """Fetch details for a single story ID."""
    url = ITEM_URL.format(story_id)
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Failed to fetch story {story_id}: {e}")
        return None


def matches_category(title, keywords):
    """Check if any keyword appears in the title (case-insensitive)."""
    title_lower = title.lower()
    return any(keyword.lower() in title_lower for keyword in keywords)


def main():
    print("Fetching top 500 story IDs...")
    top_ids = fetch_top_story_ids(500)

    if not top_ids:
        print("No story IDs retrieved. Exiting.")
        return

    # Cache fetched story objects to avoid duplicate API requests across category loops
    story_cache = {}
    used_story_ids = set()
    collected_stories = []

    for category, keywords in CATEGORIES.items():
        print(f"Collecting stories for category: '{category}'...")
        category_count = 0

        for story_id in top_ids:
            if category_count >= MAX_PER_CATEGORY:
                break

            # Skip stories already assigned to a previous category
            if story_id in used_story_ids:
                continue

            # Fetch from API only if not already cached
            if story_id not in story_cache:
                story_cache[story_id] = fetch_story_details(story_id)

            story = story_cache[story_id]

            # Validate story data and ensure it has a title
            if not story or not isinstance(story, dict) or "title" not in story:
                continue

            title = story.get("title", "")
            if matches_category(title, keywords):
                record = {
                    "post_id": story.get("id"),
                    "title": title,
                    "category": category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by", "unknown"),
                    "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                }
                collected_stories.append(record)
                used_story_ids.add(story_id)
                category_count += 1

        print(f"  -> Collected {category_count} stories for '{category}'.")
        # Wait 2 seconds between each category loop
        time.sleep(2)

    # Ensure data/ directory exists
    os.makedirs("data", exist_ok=True)

    # Save to data/trends_YYYYMMDD.json
    date_str = datetime.now().strftime("%Y%m%d")
    output_path = os.path.join("data", f"trends_{date_str}.json")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(collected_stories, f, indent=4, ensure_ascii=False)

    print(f"\nCollected {len(collected_stories)} stories. Saved to {output_path}")


if __name__ == "__main__":
    main()
