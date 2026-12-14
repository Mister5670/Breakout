"""Настройки одностраничной справки Sphinx."""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

project = "Призма-отбой"
author = "Команда проекта"
language = "ru"
extensions = ["sphinx.ext.autodoc"]
templates_path = ["_templates"]
html_theme = "basic"
html_copy_source = False
html_permalinks = False
autodoc_member_order = "bysource"
