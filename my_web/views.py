from rest_framework.decorators import api_view, APIView
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializer import *
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .permission import *
from django.core.paginator import Paginator
from django.contrib.auth import login, authenticate
from rest_framework import generics
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework import filters
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate






class CategoryListAPIView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer



class EventDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer




class RegisterAPIView(APIView):
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({'message': 'Registration successful','username': user.username},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)




class LoginAPIView(APIView):
    permission_classes = [AllowAny]
    serializer_class = LoginSerializer

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username,password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({'refresh': str(refresh),'access': str(refresh.access_token)})
        return Response( {'error': 'Username or password is error'}, status=status.HTTP_401_UNAUTHORIZED)






class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        try:
            refresh_token = request.data.get('refresh')
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({'message': 'Logout successful'},status=status.HTTP_200_OK)
        except Exception as error: 
            return Response({'error': 'Invalid refresh token'},status=status.HTTP_400_BAD_REQUEST)







class CategoryViewset(ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Category.objects.all()
    serializer_class = CategorySerializer






class EventCreateList(generics.CreateAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)




class Orderview(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, pk):
        event = get_object_or_404(Event, pk=pk)
        serializer = OrderSerializer(data=request.data)
        if not serializer.is_valid():
            return Response( serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        if event.status == "complete":
            return Response({"error": "You can't complete order"})
        tickets = serializer.validated_data["tickets"]
        if event.total_ticket < tickets:
            return Response({"error": "Tickets not enough"})
        event.total_ticket -= tickets
        event.save()
        serializer.save(user=request.user, event=event, total_price = tickets*event.ticket_price)
        return Response({"message": "Order created successfully"},status=status.HTTP_201_CREATED)






class MyOrderview(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        orders = Order.objects.filter(user = request.user)
        serializer = OrderSerializer(orders, many = True)
        date = request.query_params.get("data")
        if date:
            orders = orders.filter(created_at__date = date)
        
        return Response(serializer.data, status=status.HTTP_200_OK)








class EventViewSet(ModelViewSet):
    search_fields = ['title', 'description', 'location']
    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            if user.is_staff:
                return Event.objects.all()
            return Event.objects.filter(organizer=user)

    
    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)





class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer





class CreatCategoryViewset(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer






class UpdateDeletecategory(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer












class ProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        serializer = ProfileSerializer(request.user)
        return Response(serializer.data)


    def put(self, request):
        serializer = ProfileSerializer(request.user,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)





class EventListAPIView(APIView):
    def get(self, request):
        events = Event.objects.filter(status__in=["going", "before"])
        serializer = EventSerializer(events, many=True)
        return Response(serializer.data)






class CancelOrderAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, pk):
            order = get_object_or_404(Order.objects.select_for_update(),pk=pk,user=request.user)
            if order.status == 'cancelled':
                return Response( {'error': 'Order already cancelled'}, status=400)
            event = Event.objects.select_for_update().get( pk=order.event.pk)
            event.available_tickets += order.tickets
            event.save()
            order.status = 'cancelled'
            order.save()
            return Response({'message': 'Order cancelled successfully'})