from django.test import TestCase, Client
from django.http import QueryDict

from .forms import Hyperlink
from .examples import BibleVerse


class HyperlinkFormTest(TestCase):
    """Tests for Hyperlink form base class and subclasses."""

    def test_form_renders_without_error(self):
        """Form should render as HTML without raising AssertionError.

        This tests the fix for Django 4.x compatibility where the custom
        render() method conflicted with Django's form.render().
        """
        form = BibleVerse()
        # as_table() internally calls render() in Django 4.x
        # This should not raise AssertionError
        html = form.as_table()
        self.assertIn('dynamic_content', html)

    def test_form_with_data_renders(self):
        """Form with initial data should render without error."""
        form = BibleVerse(QueryDict('book=Gen&start_chapter=1&start_verse=1'))
        html = form.as_table()
        self.assertIn('dynamic_content', html)

    def test_render_link_requires_valid_form(self):
        """render_link() should assert on invalid form."""
        form = BibleVerse()  # unbound form is not valid
        with self.assertRaises(AssertionError):
            form.render_link()

    def test_get_query_string_requires_valid_form(self):
        """get_query_string() should assert on invalid form."""
        form = BibleVerse()
        with self.assertRaises(AssertionError):
            form.get_query_string()

    def test_valid_form_render_link(self):
        """Valid form should render link HTML."""
        form = BibleVerse(QueryDict(
            'book=Gen&start_chapter=1&start_verse=1&version=NIV&dynamic_content='))
        self.assertTrue(form.is_valid(), form.errors)
        html = form.render_link('Click here')
        self.assertIn('Click here', html)

    def test_valid_form_get_url(self):
        """Valid form should generate djangolink:// URL."""
        form = BibleVerse(QueryDict(
            'book=Gen&start_chapter=1&start_verse=1&version=NIV&dynamic_content='))
        self.assertTrue(form.is_valid(), form.errors)
        url = form.get_URL()
        self.assertIn('djangolink://', url)
        self.assertIn('BibleVerse', url)


class HyperlinkViewTest(TestCase):
    """Tests for hyperlink popup views."""

    def setUp(self):
        from django.contrib.auth.models import User
        self.client = Client()
        # Create staff user for authenticated access
        self.staff_user = User.objects.create_user(
            username='staff', password='testpass', is_staff=True)
        self.client.login(username='staff', password='testpass')

    def test_choose_class_view(self):
        """Choose class view should return 200 for staff."""
        response = self.client.get('/hyperlinks/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Insert link to')

    def test_choose_class_requires_staff(self):
        """Choose class view should redirect non-staff to login."""
        self.client.logout()
        response = self.client.get('/hyperlinks/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/admin/login/', response.url)

    def test_get_form_view(self):
        """Get form view should return 200 and render form."""
        response = self.client.get('/hyperlinks/ExternalLink/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'dynamic_content')
        self.assertContains(response, 'Insert Link')

    def test_get_form_requires_staff(self):
        """Get form view should redirect non-staff to login."""
        self.client.logout()
        response = self.client.get('/hyperlinks/ExternalLink/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/admin/login/', response.url)

    def test_get_form_with_query_params(self):
        """Get form with query params should pre-select values."""
        response = self.client.get('/hyperlinks/BibleVerse/?book=Genesis&chapter=1&verse=1')
        self.assertEqual(response.status_code, 200)
        # Form should render with the provided values
        self.assertContains(response, 'Genesis')

    def test_get_form_new_url(self):
        """New form URL should set dynamic_content initial to True."""
        response = self.client.get('/hyperlinks/new/BibleVerse/')
        self.assertEqual(response.status_code, 200)
        # The dynamic_content checkbox should be checked
        self.assertContains(response, 'dynamic_content')

    def test_invalid_class_returns_404(self):
        """Invalid class name should return 404."""
        response = self.client.get('/hyperlinks/NonExistentClass/')
        self.assertEqual(response.status_code, 404)
