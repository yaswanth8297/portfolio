import json
from pathlib import Path
from typing import Any

from django.conf import settings

PROJECT_CATEGORIES = [
    {'slug': 'all', 'label': 'All'},
    {'slug': 'python-ai', 'label': 'Python & AI'},
    {'slug': 'web', 'label': 'Web'},
    {'slug': 'mobile-systems', 'label': 'Mobile & Systems'},
]


def _load_json(filename: str) -> Any:
    path = Path(settings.DATA_DIR) / filename
    with path.open('r', encoding='utf-8') as handle:
        return json.load(handle)


def get_profile() -> dict[str, Any]:
    return _load_json('profile.json')


def get_projects(category: str = 'all') -> list[dict[str, Any]]:
    projects: list[dict[str, Any]] = _load_json('projects.json')
    if not category or category == 'all':
        return projects
    return [
        project
        for project in projects
        if category in project.get('categories', [project.get('category')])
    ]


def get_project_by_slug(slug: str) -> dict[str, Any] | None:
    for project in get_projects('all'):
        if project.get('slug') == slug:
            return project
    return None


def get_project_categories_with_counts() -> list[dict[str, Any]]:
    all_projects = get_projects('all')
    result = []
    for cat in PROJECT_CATEGORIES:
        slug = cat['slug']
        count = len(all_projects) if slug == 'all' else len(get_projects(slug))
        result.append({**cat, 'count': count})
    return result


def get_skills() -> list[dict[str, Any]]:
    return _load_json('skills.json')


def get_achievements() -> list[dict[str, Any]]:
    return _load_json('achievements.json')
