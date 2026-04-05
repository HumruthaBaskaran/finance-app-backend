from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from django.db.models import Sum
from django.db.models.functions import TruncMonth
from finance.models import FinancialRecord
from rest_framework import status


class DashboardSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        records = FinancialRecord.objects.filter(user=user)

        total_income = records.filter(type='income').aggregate(total=Sum('amount'))['total'] or 0
        total_expense = records.filter(type='expense').aggregate(total=Sum('amount'))['total'] or 0

        net_balance = total_income - total_expense

        return Response({
            "total_income": total_income,
            "total_expense": total_expense,
            "net_balance": net_balance
        },status=status.HTTP_200_OK)

class CategorySummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        data = (
            FinancialRecord.objects
            .filter(user=user)
            .values('category')
            .annotate(total=Sum('amount'))
            .order_by('-total')
        )

        return Response(data, status=status.HTTP_200_OK)
    
class RecentTransactionsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        records = (
            FinancialRecord.objects
            .filter(user=user)
            .order_by('-created_at')[:5]
        )

        data = [
            {
                "amount": r.amount,
                "type": r.type,
                "category": r.category,
                "date": r.date
            }
            for r in records
        ]

        return Response(data, status=status.HTTP_200_OK)

    
class MonthlyTrendsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        data = (
            FinancialRecord.objects
            .filter(user=user)
            .annotate(month=TruncMonth('date'))
            .values('month')
            .annotate(total=Sum('amount'))
            .order_by('month')
        )

        return Response(data, status=status.HTTP_200_OK)

