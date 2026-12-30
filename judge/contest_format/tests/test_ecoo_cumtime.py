from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from judge.contest_format.ecoo import ECOOContestFormat
from judge.models import ContestSubmission, Language, Submission
from judge.models.tests.util import create_contest, create_contest_participation, create_contest_problem, create_user


class ECOOCumtimeTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        start_time = timezone.now() - timezone.timedelta(days=1)
        cls.contest = create_contest(key='ecoo', format_name='ecoo', start_time=start_time,
                                     end_time=start_time + timezone.timedelta(hours=3))
        cls.participation = create_contest_participation(cls.contest, create_user('alice').profile)

        cls.submit('solved', (10, 'AC', 100))
        cls.submit('solved_then_zero', (15, 'AC', 100), (40, 'WA', 0), (100, 'CE', 0))
        cls.submit('never_scored', (20, 'WA', 0), (80, 'WA', 0))
        cls.submit('only_compile_error', (90, 'CE', 0))

    @classmethod
    def submit(cls, code, *submissions):
        problem = create_contest_problem(cls.contest, code)
        for minutes, result, points in submissions:
            submission = Submission.objects.create(
                user=cls.participation.user, problem=problem.problem, language=Language.get_python3(), status='D',
                result=result, contest_object=cls.contest,
            )
            # `date` is set by `auto_now_add`.
            Submission.objects.filter(id=submission.id).update(
                date=cls.contest.start_time + timezone.timedelta(minutes=minutes),
            )
            ContestSubmission.objects.create(submission=submission, problem=problem, participation=cls.participation,
                                             points=points)

    def test_cumtime(self):
        for cumtime, minutes in (
            (None, 0),
            (False, 0),
            (True, 10 + 40 + 80),
            ('all', 10 + 40 + 80),
            ('sum', 10 + 40),
            ('max', 40),
        ):
            with self.subTest(cumtime=cumtime):
                config = {'cumtime': cumtime, 'first_ac_bonus': 0, 'time_bonus': 0}
                ECOOContestFormat.validate(config)
                ECOOContestFormat(self.contest, config).update_participation(self.participation)
                self.participation.refresh_from_db()
                self.assertEqual(self.participation.score, 100)
                self.assertEqual(self.participation.cumtime, minutes * 60)

    def test_validate(self):
        for cumtime in ('', 'none', 'ALL', 0, 1, ['all']):
            with self.subTest(cumtime=cumtime), self.assertRaises(ValidationError):
                ECOOContestFormat.validate({'cumtime': cumtime})

    def test_get_short_form_display(self):
        displays = {cumtime: list(ECOOContestFormat(self.contest, {'cumtime': cumtime}).get_short_form_display())[-1]
                    for cumtime in (None, False, True, 'all', 'sum', 'max')}
        self.assertEqual(displays[True], displays['all'])
        self.assertEqual(displays[False], displays[None])
        self.assertIn('**not** be broken', displays[None])
        self.assertIn('**all** problems', displays['all'])
        self.assertIn('sum of the last submission time', displays['sum'])
        self.assertIn('time of the last submission', displays['max'])
