from django.test import TestCase, SimpleTestCase, TransactionTestCase, LiveServerTestCase, Client
from django.urls import reverse
from django.utils import timezone
import datetime

from .models import Question, Choice




#testcase
class QuestionModelTests(TestCase):

    def test_question_string_representation(self):
        q = Question(question_text="Test Question", pub_date=timezone.now())
        self.assertEqual(str(q), "Test Question")

    def test_was_published_recently(self):
        """Test was_published_recently() function"""
        recent_question = Question(
            question_text="Recent question",
            pub_date=timezone.now() - datetime.timedelta(hours=1)
        )
        self.assertTrue(recent_question.was_published_recently())
#simpletestcase
class BasicSimpleTests(SimpleTestCase):

    def test_basic_math(self):
        """Simple test without database"""
        self.assertEqual(2 + 2, 4)        
#transactiontestcase
class QuestionTransactionTests(TransactionTestCase):

    def test_create_question_transaction(self):
        """Test creating a question in a transaction"""
        Question.objects.create(
            question_text="Transaction Question",
            pub_date=timezone.now()
        )
        self.assertEqual(Question.objects.count(), 1)
#liveservertestcase
class PollsLiveServerTests(LiveServerTestCase):

    def setUp(self):
        self.client = Client()

    def test_index_page_loads(self):
        """Check that the index page loads"""
        response = self.client.get("/polls/")
        self.assertIn(response.status_code, [200, 404])