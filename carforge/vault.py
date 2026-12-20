"""Read car designs from the Obsidian vault.

Each car is a note in vault/Cars/ whose frontmatter (Obsidian "Properties")
holds the CarSpec values. Only plain YAML is needed, so this module has its
own tiny frontmatter reader: Blender's Python ships without PyYAML.
"""

import os
import re

from .profiles import shape_problems
from .spec import CarSpec

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT_DIR = os.path.join(PROJECT_ROOT, "vault")
CARS_DIR = os.path.join(VAULT_DIR, "Cars")
RENDERS_DIR = os.path.join(VAULT_DIR, "Renders")
BLENDS_DIR = os.path.join(PROJECT_ROOT, "blends")


def _scalar(text: str):
    text = text.strip()
    if text == "" or text in ("null", "~"):
        return None
    if (text[0] == text[-1]) and text[0] in "\"'" and len(text) >= 2:
        return text[1:-1]
    if text.lower() in ("true", "false"):
        return text.lower() == "true"
    if text.startswith("[") and text.endswith("]"):
        inner = text[1:-1].strip()
        return [_scalar(p) for p in inner.split(",")] if inner else []
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        return text


def parse_frontmatter(text: str) -> dict:
    """Parse the leading '---' YAML block of a note (flat keys, simple lists)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    data, current_list_key = {}, None
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        item = re.match(r"^\s+-\s*(.*)$", line) or re.match(r"^-\s+(.*)$", line)
        if item and current_list_key:
            data[current_list_key].append(_scalar(item.group(1)))
            continue
        m = re.match(r"^([A-Za-z_][\w\- ]*):\s*(.*)$", line)
        if not m:
            continue
        key, value = m.group(1).strip(), m.group(2)
        if value.strip() == "":
            data[key] = []
            current_list_key = key
        else:
            # strip a trailing " # comment" outside quotes
            if "#" in value and not value.strip().startswith(("'", '"', "#")):
                value = value.split(" #", 1)[0]
            data[key] = _scalar(value)
            current_list_key = None
    return data


def list_cars() -> list:
    """Names of all car notes in vault/Cars (without .md)."""
    if not os.path.isdir(CARS_DIR):
        return []
    return sorted(f[:-3] for f in os.listdir(CARS_DIR) if f.endswith(".md"))


def note_path(name_or_path: str) -> str:
    if os.path.isfile(name_or_path):
        return name_or_path
    name = name_or_path[:-3] if name_or_path.endswith(".md") else name_or_path
    path = os.path.join(CARS_DIR, name + ".md")
    if not os.path.isfile(path):
        raise FileNotFoundError(f"no car note '{name}'. Cars in the vault: {', '.join(list_cars())}")
    return path


def load_spec(name_or_path: str) -> CarSpec:
    """Load a CarSpec from a car note, by note name ("Sedan") or path."""
    path = note_path(name_or_path)
    with open(path, encoding="utf-8") as fh:
        data = parse_frontmatter(fh.read())
    data.setdefault("name", os.path.splitext(os.path.basename(path))[0])
    spec = CarSpec.from_dict(data)
    problems = spec.validate()
    if not problems:
        problems = shape_problems(spec)
    if problems:
        raise ValueError(f"{os.path.basename(path)}: " + "; ".join(problems))
    return spec


def safe_filename(name: str) -> str:
    """Keep the note name (spaces too) so ![[Renders/<name>.png]] works; drop illegal characters."""
    return re.sub(r'[<>:"/\\|?*]+', "_", name).strip(" .") or "car"
