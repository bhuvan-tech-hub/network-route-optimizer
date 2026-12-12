from rest_framework import generics

from .models import Edge, Node
from .serializers import EdgeSerializer, NodeSerializer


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
