from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from .data_loader import (
    PROJECT_CATEGORIES,
    get_achievements,
    get_profile,
    get_project_by_slug,
    get_project_categories_with_counts,
    get_projects,
    get_skills,
)
from .forms import ContactForm


def _base_context(active_category: str = 'all') -> dict:
    valid_slugs = {c['slug'] for c in PROJECT_CATEGORIES}
    if active_category not in valid_slugs:
        active_category = 'all'

    projects = get_projects(active_category)
    featured_project = next((p for p in projects if p.get('featured')), None)
    remaining = [p for p in projects if p is not featured_project]
    if active_category == 'all':
        highlight_projects = [p for p in remaining if p.get('highlight')][:4]
    else:
        flagged = [p for p in remaining if p.get('highlight')]
        highlight_projects = flagged[:4] if flagged else remaining[:4]
    ledger_projects = [p for p in remaining if p not in highlight_projects]

    return {
        'profile': get_profile(),
        'projects': projects,
        'featured_project': featured_project,
        'highlight_projects': highlight_projects,
        'ledger_projects': ledger_projects,
        'categories': get_project_categories_with_counts(),
        'active_category': active_category,
        'skills': get_skills(),
        'achievements': get_achievements(),
    }


@require_GET
def index(request: HttpRequest) -> HttpResponse:
    category = request.GET.get('category', 'all')
    context = _base_context(category)
    context['form'] = ContactForm()
    return render(request, 'portfolio/index.html', context)


@require_GET
def filter_projects(request: HttpRequest) -> HttpResponse:
    category = request.GET.get('category', 'all')
    context = _base_context(category)
    if request.headers.get('HX-Request'):
        return render(request, 'portfolio/partials/project_grid.html', context)
    context['form'] = ContactForm()
    return render(request, 'portfolio/index.html', context)


@require_GET
def project_detail(request: HttpRequest, slug: str) -> HttpResponse:
    project = get_project_by_slug(slug)
    if project is None:
        raise Http404('Project not found')
    context = {'project': project, 'profile': get_profile()}
    if request.headers.get('HX-Request'):
        return render(request, 'portfolio/partials/project_modal.html', context)
    return render(request, 'portfolio/project_detail.html', context)


@require_POST
def contact_submit(request: HttpRequest) -> HttpResponse:
    form = ContactForm(request.POST)
    if form.is_valid():
        saved = form.save()
        context = {
            'submitted': True,
            'sender_name': saved.name,
            'form': ContactForm(),
        }
        status_code = 200
    else:
        context = {
            'submitted': False,
            'form': form,
        }
        status_code = 200

    if request.headers.get('HX-Request'):
        return render(
            request,
            'portfolio/partials/contact_feedback.html',
            context,
            status=status_code,
        )

    full_context = _base_context('all')
    full_context.update(context)
    return render(request, 'portfolio/index.html', full_context)
