from django.contrib import admin
from django.urls import path, include
from api.views import ChatView, HistoryView

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/', include('accounts.urls')),

    path('api/chat/', ChatView.as_view()),
    path('api/history/', HistoryView.as_view()),
]