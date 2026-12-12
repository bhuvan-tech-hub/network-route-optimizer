from django.urls import path

from . import views

urlpatterns = [
    path("nodes", views.NodeListCreateView.as_view()),
    path("nodes/<int:pk>", views.NodeDeleteView.as_view()),
    path("edges", views.EdgeListCreateView.as_view()),
    path("edges/<int:pk>", views.EdgeDeleteView.as_view()),
    path("routes/shortest", views.ShortestRouteView.as_view()),
    path("routes/history", views.RouteHistoryView.as_view()),
]
