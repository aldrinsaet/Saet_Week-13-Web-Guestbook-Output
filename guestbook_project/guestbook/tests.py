from django.test import TestCase, Client
from django.urls import reverse
from .forms import EntryForm
from .models import Entry


class GuestbookTests(TestCase):
    def test_get_shows_unbound_form_with_csrf_token(self):
        r = self.client.get(reverse('guestbook'))
        self.assertEqual(r.status_code, 200)
        self.assertFalse(r.context['form'].is_bound)
        self.assertContains(r, 'csrfmiddlewaretoken')

    def test_post_without_csrf_token_is_403(self):
        strict = Client(enforce_csrf_checks=True)
        r = strict.post(reverse('guestbook'), {'name': 'Ana', 'message': 'Hi'})
        self.assertEqual(r.status_code, 403)
        self.assertEqual(Entry.objects.count(), 0)

    def test_blank_message_is_invalid_and_rerenders_with_errors(self):
        r = self.client.post(reverse('guestbook'), {'name': 'Ana', 'message': ''})
        self.assertEqual(r.status_code, 200)               # re-render, no crash
        self.assertIn('message', r.context['form'].errors)
        self.assertContains(r, 'This field is required.')
        self.assertEqual(Entry.objects.count(), 0)         # nothing saved

    def test_blank_name_is_invalid(self):
        self.assertFalse(EntryForm({'name': '', 'message': 'Hello'}).is_valid())

    def test_valid_entry_is_saved_and_redirects(self):
        r = self.client.post(reverse('guestbook'), {'name': 'Ana', 'message': 'Great site!'})
        self.assertRedirects(r, reverse('guestbook'))
        self.assertEqual(Entry.objects.count(), 1)
        self.assertContains(self.client.get(reverse('guestbook')), 'Great site!')
