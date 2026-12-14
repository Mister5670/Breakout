"""Запись результата каждой партии в отдельный файл JSON."""

import json
from datetime import datetime
from pathlib import Path
from uuid import uuid4


def save_result(session, player, initial_lives, directory):
    """Сохранить завершённую или прерванную партию и вернуть путь к файлу."""
    outcome = session.state if session.state in ("won", "lost") else "interrupted"
    record = {
        "player": player,
        "finished_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "difficulty": session.difficulty,
        "outcome": outcome,
        "score": session.wall.score,
        "lives_at_start": initial_lives,
        "lives_left": session.lives,
        "serves": session.serves,
    }
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"round-{uuid4().hex}.json"
    # Сначала пишем целую запись, затем даём файлу окончательное имя.
    temporary = path.with_suffix(".tmp")
    try:
        temporary.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)
    return path
