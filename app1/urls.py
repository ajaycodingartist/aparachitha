from django.urls import path
# from app1.views import index
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import register, CategoryViewSet, TransactionViewSet, MonthlySummaryAPIView 
# urlpatterns = [
#     path('', index, name='home')
# ]

router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register('transactions', TransactionViewSet, basename='transaction')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', register, name='register'),       # User registration
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),  # JWT login
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('summary/', MonthlySummaryAPIView.as_view(), name='monthly-summary'), 
    # path('summary/', MonthlySummaryAPIView.as_view()),
]