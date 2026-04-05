import django_filters
from .models import FinancialRecord

class FinancialRecordFilter(django_filters.FilterSet):
    start_date = django_filters.DateFilter(field_name="date", lookup_expr='gte')
    end_date = django_filters.DateFilter(field_name="date", lookup_expr='lte')
    category = django_filters.CharFilter(field_name="category", lookup_expr='icontains')
    type = django_filters.CharFilter(field_name="type")

    class Meta:
        model = FinancialRecord
        fields = ['type', 'category']