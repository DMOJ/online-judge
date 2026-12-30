from django.test import TestCase
from django.urls import reverse

from judge.models.tests.util import create_contest, create_user


class ContestParticipationTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = create_user(username='user')
        create_contest(key='contest', is_visible=True)

    def test_missing_user(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('contest_participation', args=['contest', 'nobody']))
        self.assertContains(response, 'No user handle &#34;nobody&#34;.', status_code=404)
