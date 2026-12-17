from django.test import TestCase
from django.urls import reverse

from .data_loader import get_projects
from .models import ContactMessage


class PortfolioViewsTests(TestCase):
    def test_index_renders_successfully(self) -> None:
        response = self.client.get(reverse('portfolio:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Yaswanth Vavilapalli')
        self.assertContains(response, 'CareerPilot AI')
        self.assertContains(response, '592 / 600 (98.67%)')

    def test_projects_loaded_from_json(self) -> None:
        projects = get_projects('all')
        self.assertEqual(len(projects), 12)
        slugs = {p['slug'] for p in projects}
        self.assertNotIn('warehouse-management-system', slugs)
        career_pilot = next(p for p in projects if p['slug'] == 'careerpilot-ai')
        self.assertEqual(career_pilot['live_url'], 'https://internship-career-pilot.vercel.app/')
        oceanview = next(p for p in projects if p['slug'] == 'oceanview-3d')
        self.assertEqual(oceanview['repo_url'], 'https://github.com/yaswanth8297/SIH_3D')

    def test_htmx_project_filtering(self) -> None:
        url = reverse('portfolio:filter_projects')
        for category, expected_title in [
            ('python-ai', 'Fake News Detection (ML)'),
            ('web', 'Farm to Pharmacy (HerbLink)'),
            ('mobile-systems', 'Transporter Bill Generator'),
        ]:
            response = self.client.get(
                url,
                {'category': category},
                HTTP_HX_REQUEST='true',
            )
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, expected_title)

    def test_project_detail_modal_and_page(self) -> None:
        url = reverse('portfolio:project_detail', args=['careerpilot-ai'])
        htmx_res = self.client.get(url, HTTP_HX_REQUEST='true')
        self.assertEqual(htmx_res.status_code, 200)
        self.assertContains(htmx_res, 'ATS resume auditor')

        full_res = self.client.get(url)
        self.assertEqual(full_res.status_code, 200)
        self.assertContains(full_res, 'CareerPilot AI')

    def test_contact_form_valid_submission(self) -> None:
        url = reverse('portfolio:contact_submit')
        response = self.client.post(
            url,
            {
                'name': 'Priya Nair',
                'email': 'priya@example.com',
                'subject': 'Backend Internship',
                'message': 'Would like to discuss a Python Django role.',
            },
            HTTP_HX_REQUEST='true',
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Message received, Priya Nair')
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_contact_form_rejects_invalid_input(self) -> None:
        url = reverse('portfolio:contact_submit')
        response = self.client.post(
            url,
            {
                'name': 'A',
                'email': 'invalid-email',
                'subject': 'Hi',
                'message': 'Short',
            },
            HTTP_HX_REQUEST='true',
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Enter your name')
        self.assertEqual(ContactMessage.objects.count(), 0)
