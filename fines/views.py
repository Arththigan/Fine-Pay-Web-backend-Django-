from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Fine
from .serializers import FineSerializer


class FineViewSet(viewsets.ModelViewSet):
    queryset = Fine.objects.all().order_by('id')  # optional: newest first
    serializer_class = FineSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # ✅ Automatically set created_by to the logged-in user (police)
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=['patch'], url_path='pay')
    def pay_fine(self, request, pk=None):
        """Custom endpoint to mark a fine as paid"""
        fine = self.get_object()
        fine.paid = True
        fine.save()
        return Response(
            {"message": "Fine marked as paid", "fine": FineSerializer(fine).data},
            status=status.HTTP_200_OK
        )
