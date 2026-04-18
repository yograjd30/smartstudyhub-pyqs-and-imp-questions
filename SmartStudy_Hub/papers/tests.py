from django.test import TestCase
from .models import Paper

class PaperModelTest(TestCase):

    def setUp(self):
        Paper.objects.create(title="Sample Paper 1", year=2022, subject="Mathematics", content="This is a sample content for Mathematics paper.")
        Paper.objects.create(title="Sample Paper 2", year=2021, subject="Physics", content="This is a sample content for Physics paper.")

    def test_paper_creation(self):
        paper1 = Paper.objects.get(title="Sample Paper 1")
        paper2 = Paper.objects.get(title="Sample Paper 2")
        self.assertEqual(paper1.year, 2022)
        self.assertEqual(paper2.subject, "Physics")

    def test_paper_str(self):
        paper = Paper.objects.get(title="Sample Paper 1")
        self.assertEqual(str(paper), "Sample Paper 1")