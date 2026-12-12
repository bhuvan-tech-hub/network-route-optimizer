from django.db import models


class Node(models.Model):
    name = models.CharField(max_length=100, unique=True)


class Edge(models.Model):
    source = models.ForeignKey(Node, on_delete=models.CASCADE, related_name="+")
    destination = models.ForeignKey(Node, on_delete=models.CASCADE, related_name="+")
    latency = models.FloatField()

    class Meta:
        unique_together = ["source", "destination"]  # no duplicate edges


class RouteQuery(models.Model):
    # Plain text, not foreign keys, so history is kept even if a node is deleted later.
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    total_latency = models.FloatField()
    path = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
