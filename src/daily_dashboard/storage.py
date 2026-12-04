import json
from datetime import datetime
from pathlib import Path

RESULTS_FILE = Path("last_results.json")


def save_results(city, cards):
    data = {
        "city": city,
        "saved_at": datetime.now().isoformat(timespec="seconds"),
        "cards": [card.to_dict() for card in cards],
    }
    RESULTS_FILE.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )