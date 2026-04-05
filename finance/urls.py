from rest_framework.routers import DefaultRouter
from .views import FinancialRecordViewSet

router = DefaultRouter()
router.register('records', FinancialRecordViewSet, basename='records')

urlpatterns = router.urls