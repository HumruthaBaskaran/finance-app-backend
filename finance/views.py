from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import FinancialRecord
from .serializers import FinancialRecordSerializer
from .filters import FinancialRecordFilter
from users.permissions import IsAnalyst
from rest_framework.filters import SearchFilter


class FinancialRecordViewSet(viewsets.ModelViewSet):
    serializer_class = FinancialRecordSerializer
    permission_classes = [IsAuthenticated, IsAnalyst]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['category', 'notes']
    filterset_class = FinancialRecordFilter

    def get_queryset(self):
        return FinancialRecord.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    def perform_destroy(self, instance):
        instance.is_deleted = True
        instance.save()
    
    def get_queryset(self):
        return FinancialRecord.objects.filter(
            user=self.request.user,
            is_deleted=False
        ).order_by('-date')