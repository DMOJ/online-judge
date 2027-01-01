from django.contrib.admin.sites import AdminSite
from django.contrib.contenttypes.models import ContentType
from django.test import TestCase
from django.urls import reverse

from judge.admin.ticket import TicketAdmin
from judge.models import Ticket
from judge.models.tests.util import create_user


class TicketTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.ticket = Ticket.objects.create(
            title='basic',
            user=create_user(username='normal').profile,
            content_type=ContentType.objects.get_for_model(Ticket),
            object_id=1,
        )

    def test_get_absolute_url(self):
        self.assertEqual(self.ticket.get_absolute_url(), reverse('ticket', args=[self.ticket.id]))

    def test_admin_show_public(self):
        admin_view = TicketAdmin(Ticket, AdminSite())
        html = admin_view.show_public(self.ticket)
        self.assertIn('href="%s"' % self.ticket.get_absolute_url(), html)
        self.assertIn('View on site', html)
