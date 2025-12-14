from rest_framework.authentication import BaseAuthentication

from profiles.models import ProfileToken

class ProfileTokenAuthentication(BaseAuthentication):
    def authenticate(self, request):
        token = request.headers.get('Authorization')
        if not token:
            return None, None
        try:
            profile_token = ProfileToken.objects.select_related('profile').get(token=token)
            return (profile_token.profile, profile_token)
        except ProfileToken.DoesNotExist:
            return None, None
    
