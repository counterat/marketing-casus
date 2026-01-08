from django.db import transaction
from django.http.response import JsonResponse
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.views import Response
from marketingbackend.utils import with_query_params
from profiles.auth import ProfileTokenAuthentication
from profiles.llm import generate_profile_insights
from profiles.permissions import AllowOnlyAnonymousToCreate
from profiles.prompts import Prompts, prompt_builder
from profiles.schemas import ProfileInsightsResponse
from .models import Profile, ProfileToken
from .serializers import ProfileSerializer
from exhibits.models import UserExhibit, Exhibit

# Create your views here.
class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [AllowOnlyAnonymousToCreate]
    authentication_classes = [ProfileTokenAuthentication]

    @with_query_params(from_json_payload=True)
    def create(self, request: Request, name: str, field_of_work: str, age: int, city: str, *args, **kwargs):
        if request.user and request.user is not None:
            return Response(
                {"detail": "You already have a profile. Creation of a new one is not allowed."},
                status=403
            )

        with transaction.atomic():
            profile = Profile.objects.create(
                name=name,
                field_of_work=field_of_work,
                age=age,
                city=city
            )
            profile_token = ProfileToken.create_for_profile(profile)
            profile.save()
            profile_token.save()
            return JsonResponse(
                data={
                    "token": profile_token.token
                }
            )

    def list(self, request, *args, **kwargs):
        return Response({"detail": "Listing profiles is not allowed."}, status=403)

    def retrieve(self, request, pk=None):
        profile = request.user
        serializer = self.get_serializer(profile)
        return Response(serializer.data)

    def update(self, request, pk=None):
        return Response({"detail": "Updating profiles is not allowed."}, status=403)


    def partial_update(self, request, pk=None):
        return Response({"detail": "Partial updating profiles is not allowed."}, status=403)

    def destroy(self, request, pk=None):
        return Response({"detail": "Destroying profiles is not allowed."}, status=403)

    @action(detail=False, methods=['get'])
    def profile_insights(self, request):
        current_profile = request.user
        
        # Get all exhibits favorited by the current user
        current_user_exhibits = UserExhibit.objects.filter(
            profile=current_profile
        ).select_related('exhibit', 'exhibit__section')
        if not current_user_exhibits.exists():
            return Response({
                "detail": "You haven't favorited any exhibits yet.",
            })
        instructions = Prompts.generate_profile_insights_prompt(current_user_exhibits)
        profile_insights = generate_profile_insights(instructions)
        return Response({
            "detail": "Profile insights",
            "profile_insights": profile_insights.model_dump()
        })

    @action(detail=False, methods=['get'])
    def similar_profiles(self, request):
        """
        Finds the most similar users using Weighted Cosine Similarity.
        
        Algorithm: Weighted Cosine Similarity with rarity-based weighting
        - Rare exhibits (less favorited) get higher weights
        - Cosine similarity measures angle between user preference vectors
        - Result is normalized to 0-100% similarity
        """
        import math
        
        current_profile = request.user
        
        # Get all exhibits favorited by the current user
        current_user_exhibits = UserExhibit.objects.filter(
            profile=current_profile
        ).select_related('exhibit', 'exhibit__section')
        
        if not current_user_exhibits.exists():
            return Response({
                "detail": "You haven't favorited any exhibits yet.",
                "similar_profiles": []
            })
        
        # Get all exhibits in the system
        all_exhibits = Exhibit.objects.all()
        exhibit_ids = [e.id for e in all_exhibits]
        
        # Calculate exhibit weights based on rarity (inverse frequency)
        # Less popular exhibits get higher weight
        exhibit_popularity = {}
        for exhibit_id in exhibit_ids:
            count = UserExhibit.objects.filter(exhibit_id=exhibit_id).count()
            # IDF-like weighting: log(total_users / (1 + users_who_favorited))
            total_users = Profile.objects.count()
            exhibit_popularity[exhibit_id] = count
        
        # Calculate weights (rarer = higher weight)
        total_users = max(Profile.objects.count(), 1)
        weights = {}
        for exhibit_id in exhibit_ids:
            count = exhibit_popularity.get(exhibit_id, 0)
            # IDF formula: log(N / (1 + df))
            weights[exhibit_id] = math.log((total_users + 1) / (count + 1)) + 1
        
        # Create vector for current user
        current_vector = {}
        current_exhibit_ids = set()
        for ue in current_user_exhibits:
            current_vector[ue.exhibit.id] = 1.0
            current_exhibit_ids.add(ue.exhibit.id)
        
        # Get all other users and their favorites
        other_users = Profile.objects.exclude(id=current_profile.id)
        
        user_similarities = []
        
        for other_user in other_users:
            # Create vector for other user
            other_exhibits = UserExhibit.objects.filter(
                profile=other_user
            ).values_list('exhibit_id', flat=True)
            
            other_vector = {}
            for exhibit_id in other_exhibits:
                other_vector[exhibit_id] = 1.0
            
            # Calculate Weighted Cosine Similarity
            dot_product = 0.0
            current_magnitude = 0.0
            other_magnitude = 0.0
            
            # Calculate for all exhibits
            for exhibit_id in exhibit_ids:
                weight = weights.get(exhibit_id, 1.0)
                current_val = current_vector.get(exhibit_id, 0.0)
                other_val = other_vector.get(exhibit_id, 0.0)
                
                dot_product += weight * current_val * other_val
                current_magnitude += weight * (current_val ** 2)
                other_magnitude += weight * (other_val ** 2)
            
            # Calculate cosine similarity
            if current_magnitude > 0 and other_magnitude > 0:
                cosine_sim = dot_product / (math.sqrt(current_magnitude) * math.sqrt(other_magnitude))
                
                # Convert to percentage (0-100%)
                similarity_percentage = round(cosine_sim * 100, 1)
                
                # Calculate display score (for compatibility)
                # Count exact matches and section matches
                exact_matches = len(current_exhibit_ids.intersection(other_vector.keys()))
                
                # Section matches
                current_sections = set(
                    Exhibit.objects.filter(id__in=current_exhibit_ids).values_list('section_id', flat=True)
                )
                other_sections = set(
                    Exhibit.objects.filter(id__in=other_vector.keys()).values_list('section_id', flat=True)
                )
                section_matches = len(current_sections.intersection(other_sections)) - exact_matches
                section_matches = max(0, section_matches)
                
                display_score = (exact_matches * 10) + (section_matches * 3)
                
                user_similarities.append({
                    'profile_id': other_user.id,
                    'similarity': similarity_percentage,
                    'score': display_score
                })
        
        # Sort by similarity percentage
        user_similarities.sort(key=lambda x: x['similarity'], reverse=True)
        
        # Get top 10
        top_users = user_similarities[:10]
        top_profile_ids = [u['profile_id'] for u in top_users]
        
        # Retrieve profiles
        similar_profiles = Profile.objects.filter(id__in=top_profile_ids)
        profiles_dict = {p.id: p for p in similar_profiles}
        
        # Create response
        result = []
        for user_data in top_users:
            profile = profiles_dict.get(user_data['profile_id'])
            if profile:
                result.append({
                    "profile": ProfileSerializer(profile).data,
                    "similarity_score": user_data['score'],
                    "similarity_percentage": user_data['similarity']
                })
        
        return Response({
            "count": len(result),
            "similar_profiles": result
        })

    """ @with_query_params(from_query_params=False, from_json_payload=False, from_headers=True)
    def retrieve(self, request: Request, token: str, *args, **kwargs):
         """