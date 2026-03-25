from django.test import TestCase
from .models import Query

class QueryTest(TestCase):
    def test_create_query(self):
        q = Query.objects.create(question="Test?", answer="Yes")
        self.assertEqual(q.question, "Test?")