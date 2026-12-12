from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from . import services
from .models import Edge, Node
from .serializers import (
    EdgeSerializer,
    HistoryFilterSerializer,
    NodeSerializer,
    RouteQuerySerializer,
    RouteRequestSerializer,
)


class NodeListCreateView(generics.ListCreateAPIView):
    queryset = Node.objects.order_by("id")
    serializer_class = NodeSerializer


class NodeDeleteView(generics.DestroyAPIView):
    queryset = Node.objects.all()


class EdgeListCreateView(generics.ListCreateAPIView):
    queryset = Edge.objects.order_by("id")
    serializer_class = EdgeSerializer


class EdgeDeleteView(generics.DestroyAPIView):
    queryset = Edge.objects.all()


class ShortestRouteView(APIView):
    def post(self, request):
        serializer = RouteRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)  # 400 if a node is missing or unknown
        source = serializer.validated_data["source"].name
        destination = serializer.validated_data["destination"].name

        route = services.find_shortest_route(source, destination)
        if route is None:
            error = f"No path exists between {source} and {destination}"
            return Response({"error": error}, status=404)
        return Response({"total_latency": route.total_latency, "path": route.path})


class RouteHistoryView(APIView):
    def get(self, request):
        filters = HistoryFilterSerializer(data=request.query_params)
        filters.is_valid(raise_exception=True)  # 400 for a bad limit or date
        history = services.get_history(**filters.validated_data)
        return Response(RouteQuerySerializer(history, many=True).data)
