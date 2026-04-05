from django.urls import path
from .views import (
    DashboardSummaryView,
    CategorySummaryView,
    RecentTransactionsView,
    MonthlyTrendsView
)

urlpatterns = [
    path('summary/', DashboardSummaryView.as_view()),
    path('categories/', CategorySummaryView.as_view()),
    path('recent/', RecentTransactionsView.as_view()),
    path('trends/', MonthlyTrendsView.as_view()),
]