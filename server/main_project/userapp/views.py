from django.shortcuts import render, redirect
from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view,permission_classes
from .serializers import *
import io
import csv
from .models import *
from django.contrib.auth import logout
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework import status, generics, viewsets
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from django.contrib.auth.models import User
from django.db.models import Q
from django.db.models import Count
from datetime import date, timedelta
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"detail": "Logout successful."}, status=status.HTTP_205_RESET_CONTENT)
        except TokenError:
            return Response({"detail": "Invalid token."}, status=status.HTTP_400_BAD_REQUEST)
        except KeyError:
            return Response({"detail": "Refresh token not provided."}, status=status.HTTP_400_BAD_REQUEST)




class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer

# @api_view(["POST"])
# def register(request):
#     # print(request.data)
#     serializer = UserSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response("registration Successful")
#     return Response(serializer.errors)
class RegisterUserView(APIView):
    def post(self, request, format=None):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def getuser(request):
    users = MyUser.objects.values()
    return Response(users)


class contactsGenerics(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    def get_queryset(self):
        return Contact.objects.filter(created_by=self.request.user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    # def get_queryset(self):
    #     # print(self.request.user)
    #     user = self.request.user
    #     queryset = Contact.objects.filter(created_by=user)
    #     search = self.request.query_params.get('search')
    #     if search:
    #         queryset = queryset.filter(
    #             Q(name__icontains=search) |
    #             Q(email__icontains=search) |
    #             Q(company__icontains=search) |
    #             Q(notes__icontains=search)
    #         )

    #     # Tag filter (if using tags)
    #     tags = self.request.query_params.get('tags')
    #     if tags:
    #         tag_list = tags.split(',')
    #         queryset = queryset.filter(tags__name__in=tag_list).distinct()

    #     return queryset
    
class BulkContactsCreate(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        csv_file  = request.FILES.get("csv_file")
        if not csv_file.name.endswith(".csv"):
            return Response({"error": "Invalid file format"}, status=status.HTTP_400_BAD_REQUEST)
        data_set = csv_file.read().decode("UTF-8")
        io_string = io.StringIO(data_set)
        reader = csv.reader(io_string)
        # print(io_string)
        next(reader)
        success_count = 0
        failed_rows = []
        for index, row in enumerate(reader, start=1):
            try:
                obj = {
                    "name":row[0],
                    "email":row[1],
                    "phone":row[2],
                    "company":row[3],
                    "notes":row[4],
                    "last_interaction":row[5],
                    "created_by":request.user.id
                }
            except IndexError:
                failed_rows.append({"row": index, "error": "missing columns"})
                continue
            serializer = ContactSerializer(data=obj)
            if serializer.is_valid():
                serializer.save()
                success_count += 1
            else:
                failed_rows.append({"row": index, "error": serializer.errors}) 
        return Response({"success": success_count, "failed": failed_rows, }, status=status.HTTP_207_MULTI_STATUS if failed_rows else status.HTTP_201_CREATED)
    

# class ContactListView(APIView):
#     permission_classes = [IsAuthenticated]
#     def get(self, request):
#         search = request.GET.get("search", "")
#         tags = request.GET.get("tags", "")
#         tag_list = tags.split(",") if tags else []


class DashboardSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        today = date.today()
        start_of_week = today - timedelta(days=today.weekday())

        # Total contacts
        total_contacts = Contact.objects.filter(created_by=user).count()

        # New contacts this week
        new_contacts_this_week = Contact.objects.filter(
            created_by=user,
            created_at__gte=start_of_week
        ).count()

        # Total activities (assuming Activity model has created_by)
        # total_activities = Activity.objects.filter(created_by=user).count()

        # Active tags (assuming Contact has many-to-many to Tag or tag field)
        # active_tags = Tag.objects.filter(contacts__created_by=user).distinct().count()
        active_tags = 0  # fallback

        # Contacts by Company
        company_data = (
            Contact.objects.filter(created_by=user)
            .values("company")
            .annotate(count=Count("id"))
            .order_by("-count")
        )
        contacts_by_company = {item["company"]: item["count"] for item in company_data}

        # Activities Timeline (mock for now)
        activities_timeline = {
            "2025-07-05": 2,
            "2025-07-06": 4,
            "2025-07-07": 1,
        }

        # Tag Distribution (mock)
        tag_distribution = {
            "Lead": 5,
            "Prospect": 3,
            "Client": 2,
        }

        return Response({
            "total_contacts": total_contacts,
            "new_contacts_this_week": new_contacts_this_week,
            "total_activities": 0,  # replace with real data
            "active_tags": active_tags,
            "contacts_by_company": contacts_by_company,
            "activities_timeline": activities_timeline,
            "tag_distribution": tag_distribution
        })