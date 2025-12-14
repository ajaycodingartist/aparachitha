from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Sum
from django.utils.timezone import datetime
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from .models import CustomUser, Categorys, Transactions
from .serializers import UserSerializer, CategorySerializer, TransactionSerializer
from .pagination import StandardPagination
from .filters import TransactionFilter
from rest_framework import status

# @api_view(['GET'])
# # @permission_classes([AllowAny])
# def index(request):
#     people_detail={

#         'name':'Praveen',
#         'age':'32',
#         'job':'IT Field'

#     }
#     return Response(people_detail)

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CategoryViewSet(ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Categorys.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class TransactionViewSet(ModelViewSet):
    serializer_class = TransactionSerializer
    pagination_class = StandardPagination
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = TransactionFilter
    search_fields = ['notes']

    def get_queryset(self):
        return Transactions.objects.filter(user=self.request.user).select_related('category')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class MonthlySummaryAPIView(APIView):
    def get(self, request):
        month = request.GET.get('month')
        year, month = map(int, month.split('-'))

        transactions = Transactions.objects.filter(
            user=request.user,
            date__year=year,
            date__month=month
        )

        income = transactions.filter(
            category__type='income'
        ).aggregate(total=Sum('amount'))['total'] or 0

        expense = transactions.filter(
            category__type='expense'
        ).aggregate(total=Sum('amount'))['total'] or 0

        by_category = (
            transactions
            .values('category__name')
            .annotate(total=Sum('amount'))
        )

        return Response({
            'income': income,
            'expense': expense,
            'balance': income - expense,
            'by_category': by_category
        })
