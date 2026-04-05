from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import FinancialRecord

User = get_user_model()

class FinancialRecordTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='test', password='pass')

    def test_create_record(self):
        record = FinancialRecord.objects.create(
            user=self.user,
            amount=100,
            type='income',
            category='salary',
            date='2026-04-01'
        )

        self.assertEqual(record.amount, 100)