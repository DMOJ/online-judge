from types import SimpleNamespace

from django.contrib.admin.sites import AdminSite
from django.test import TestCase

from judge.admin.problem import ProblemAdmin
from judge.models import Problem
from judge.models.tests.util import CommonDataMixin, create_problem, create_user


class ProblemAdminTestCase(CommonDataMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        super().setUpTestData()
        cls.staff = create_user(
            username='staff_problem_public_editor',
            is_staff=True,
            user_permissions=('edit_own_problem', 'edit_public_problem', 'change_public_visibility'),
        )

    def _save_related(self, problem):
        admin = ProblemAdmin(Problem, AdminSite())
        request = SimpleNamespace(user=self.staff, profile=self.staff.profile)
        form = SimpleNamespace(instance=problem, save_m2m=lambda: None)
        admin.save_related(request, form, [], True)

    def test_editor_added_as_curator_when_problem_becomes_private(self):
        problem = create_problem(code='public_to_private', is_public=True, authors=('normal',))
        self.assertTrue(problem.is_editable_by(self.staff))
        problem.is_public = False
        problem.save(update_fields=['is_public'])

        self._save_related(problem)

        self.assertTrue(problem.curators.filter(id=self.staff.profile.id).exists())
        self.assertTrue(problem.is_editable_by(self.staff))

    def test_editor_added_as_curator_when_author_removes_themselves(self):
        problem = create_problem(code='author_removed', authors=(self.staff.username,))
        self.assertTrue(problem.is_editable_by(self.staff))
        problem.authors.clear()

        self._save_related(problem)

        self.assertTrue(problem.curators.filter(id=self.staff.profile.id).exists())
        self.assertTrue(problem.is_editable_by(self.staff))

    def test_editor_not_added_as_curator_when_still_editable(self):
        problem = create_problem(code='still_editable', is_public=True, authors=(self.staff.username,))

        self._save_related(problem)

        self.assertFalse(problem.curators.filter(id=self.staff.profile.id).exists())
