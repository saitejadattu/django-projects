from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from .views import *
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
urlpatterns = [
    path("register/", RegisterUserView.as_view()),
    path('login/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path("logout/", LogoutView.as_view()),
    path("getuser/", getuser),
    path("api/contacts/", contactsGenerics.as_view({'get': 'list', 'post': 'create'})),
    path("api/contacts/<int:pk>/", contactsGenerics.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy','patch': 'partial_update'})),
    path('api/contacts/bulk_create/', BulkContactsCreate.as_view()),
    path('api/dashboard-summary/', DashboardSummaryView.as_view()),
    # path("api/contacts/", ContactListView.as_view()),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)