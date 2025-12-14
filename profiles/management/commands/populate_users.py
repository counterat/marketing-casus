from django.core.management.base import BaseCommand
from profiles.models import Profile, ProfileToken
from exhibits.models import Exhibit, UserExhibit
import random


class Command(BaseCommand):
    help = 'Populate database with test users and their random favorite exhibits'

    def handle(self, *args, **kwargs):
        self.stdout.write('Starting to populate test users...\n')

        # Sample data for generating realistic profiles
        first_names = [
            'Emma', 'Liam', 'Olivia', 'Noah', 'Ava', 'Ethan', 'Sophia', 'Mason',
            'Isabella', 'William', 'Mia', 'James', 'Charlotte', 'Benjamin', 'Amelia'
        ]
        
        last_names = [
            'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller',
            'Davis', 'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Wilson', 'Anderson'
        ]
        
        fields_of_work = [
            'Teacher', 'Engineer', 'Doctor', 'Artist', 'Scientist', 'Writer',
            'Architect', 'Designer', 'Historian', 'Archaeologist', 'Student',
            'Researcher', 'Curator', 'Photographer', 'Journalist'
        ]
        
        cities = [
            'New York', 'London', 'Paris', 'Tokyo', 'Berlin', 'Sydney',
            'Toronto', 'Barcelona', 'Amsterdam', 'Rome', 'Vienna', 'Moscow',
            'Beijing', 'Dubai', 'San Francisco'
        ]

        # Check if exhibits exist
        exhibits = list(Exhibit.objects.all())
        if not exhibits:
            self.stdout.write(self.style.ERROR(
                'No exhibits found! Please run: python manage.py populate_exhibits first'
            ))
            return

        self.stdout.write(f'Found {len(exhibits)} exhibits in database\n')

        # Create 10 test users
        created_users = 0
        for i in range(10):
            # Generate random profile data
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            name = f"{first_name} {last_name}"
            field_of_work = random.choice(fields_of_work)
            age = random.randint(18, 65)
            city = random.choice(cities)

            # Create profile
            profile = Profile.objects.create(
                name=name,
                field_of_work=field_of_work,
                age=age,
                city=city
            )

            # Create token for the profile
            token = ProfileToken.create_for_profile(profile)
            
            # Randomly favorite 3-7 exhibits
            num_favorites = random.randint(3, 7)
            favorite_exhibits = random.sample(exhibits, min(num_favorites, len(exhibits)))
            
            for exhibit in favorite_exhibits:
                UserExhibit.objects.create(
                    profile=profile,
                    exhibit=exhibit
                )
            
            created_users += 1
            self.stdout.write(
                f'✓ Created user: {name} ({field_of_work}, {age}, {city}) - '
                f'{len(favorite_exhibits)} favorites - Token: {token.token[:16]}...'
            )

        self.stdout.write(self.style.SUCCESS(
            f'\n✅ Successfully created {created_users} users with random favorites!'
        ))
        
        # Display statistics
        total_favorites = UserExhibit.objects.count()
        self.stdout.write('\n📊 Statistics:')
        self.stdout.write(f'   Total users: {Profile.objects.count()}')
        self.stdout.write(f'   Total exhibits: {len(exhibits)}')
        self.stdout.write(f'   Total favorites: {total_favorites}')
        self.stdout.write(f'   Average favorites per user: {total_favorites / Profile.objects.count():.1f}')

