from django.db import transaction
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.views import Response
from exhibits.models import Exhibit, UserExhibit
from exhibits.serializers import ExhibitSerializer
from marketingbackend.utils import with_query_params
from profiles.auth import ProfileTokenAuthentication
from profiles.permissions import AllowOnlyAuthenticated

# Create your views here.
class ExhibitViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Exhibit.objects.all()
    serializer_class = ExhibitSerializer
    permission_classes = [AllowOnlyAuthenticated]
    authentication_classes = [ProfileTokenAuthentication]

    @action(detail=False, methods=['post'])
    @with_query_params(from_json_payload=True)
    def favorite(self, request, pk=None, qr_code_id: str = None):
        with transaction.atomic():
            exhibit = Exhibit.objects.filter(qr_code_id=qr_code_id).first()
            if exhibit is None:
                return Response(status=404)
            UserExhibit.objects.create(profile=request.user, exhibit=exhibit)
            return Response(status=201, data={"detail": "Exhibit favorited successfully"})
        
    def retrieve(self, request, *args, **kwargs):
        profile = request.user
        favorite_exhibits = UserExhibit.objects.filter(profile=profile).prefetch_related('exhibit').prefetch_related('exhibit__section').all()
        exhibits = [favorite_exhibit.exhibit for favorite_exhibit in favorite_exhibits ]
        serializer = ExhibitSerializer(exhibits, many=True)
        return Response(serializer.data)