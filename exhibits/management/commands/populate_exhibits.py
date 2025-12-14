from django.core.management.base import BaseCommand
from exhibits.models import ExhibitSection, Exhibit


class Command(BaseCommand):
    help = 'Populate database with test exhibits and sections'

    def handle(self, *args, **kwargs):
        self.stdout.write('Starting to populate test data...\n')

        # Clear existing data (optional)
        ExhibitSection.objects.all().delete()
        self.stdout.write('Old data deleted.\n')

        # Create exhibit sections - National Polytechnic Museum Sofia
        sections_data = [
            {
                'name': 'Computing & Technology',
                'description': 'Evolution of computing: from early calculators to modern computers and Bulgarian contributions to IT.'
            },
            {
                'name': 'Energy & Power',
                'description': 'Generators, motors, power systems and the history of electrification in Bulgaria.'
            },
            {
                'name': 'Transportation',
                'description': 'Bulgarian automotive and railway heritage, vintage vehicles and transportation innovations.'
            },
            {
                'name': 'Communications',
                'description': 'Telegraph, telephone, radio and television - the evolution of communication technologies.'
            },
        ]

        sections = []
        for section_data in sections_data:
            section = ExhibitSection.objects.create(**section_data)
            sections.append(section)
            self.stdout.write(f'✓ Created section: {section.name}')

        # Create exhibits - National Polytechnic Museum Sofia
        exhibits_data = [
            {
                'title': 'ELKA 6521 Computer',
                'description': 'Bulgarian personal computer from 1989. Part of the IZOT/ELKA series, showcasing Bulgarian computer industry.',
                'section': sections[0],
                'image_urls': 'https://example.com/images/elka-computer.jpg'
            },
            {
                'title': 'Pravetz 8 Series',
                'description': 'Pravetz 8D computer (1985) - Bulgarian Apple II compatible computer used in schools and businesses.',
                'section': sections[0],
                'image_urls': ['https://example.com/images/pravetz-8.jpg']
            },
            {
                'title': 'Mechanical Calculator',
                'description': 'Early 20th century mechanical calculator, demonstrating pre-digital computing methods.',
                'section': sections[0],
                'image_urls': ['https://example.com/images/calculator.jpg']
            },
            {
                'title': 'Hydroelectric Turbine',
                'description': 'Original turbine from one of Bulgaria\'s first hydroelectric power stations (early 1900s).',
                'section': sections[1],
                'image_urls': ['https://example.com/images/turbine.jpg']
            },
            {
                'title': 'Electric Motor Collection',
                'description': 'Various AC and DC motors showing the evolution of electric motor technology in Bulgarian industry.',
                'section': sections[1],
                'image_urls': 'https://example.com/images/motors.jpg'
            },
            {
                'title': 'Vintage Tram Car',
                'description': 'Sofia tram from 1950s, restored to original condition. Part of Sofia\'s public transport history.',
                'section': sections[2],
                'image_urls': ['https://example.com/images/tram.jpg']
            },
            {
                'title': 'Balkan Automobile',
                'description': 'Balkan car (1970s) - Bulgarian-assembled automobile, symbol of Bulgarian automotive industry.',
                'section': sections[2],
                'image_urls': 'https://example.com/images/balkan-car.jpg'
            },
            {
                'title': 'Steam Locomotive',
                'description': 'Historic steam locomotive from the Bulgarian State Railways, early 20th century.',
                'section': sections[2],
                'image_urls': ['https://example.com/images/locomotive.jpg']
            },
            {
                'title': 'Telegraph Equipment',
                'description': 'Morse telegraph station from late 1800s, used in Bulgarian railway communications.',
                'section': sections[3],
                'image_urls': ['https://example.com/images/telegraph.jpg']
            },
            {
                'title': 'Radio Sofia Equipment',
                'description': 'Original broadcasting equipment from Radio Sofia (1930s), Bulgaria\'s first radio station.',
                'section': sections[3],
                'image_urls': ['https://example.com/images/radio.jpg']
            },  
        ]

        for exhibit_data in exhibits_data:
            exhibit = Exhibit.objects.create(**exhibit_data)
            self.stdout.write(f'✓ Created exhibit: {exhibit.title} (section: {exhibit.section.name})')

        self.stdout.write(self.style.SUCCESS(f'\n✅ Successfully created {len(sections)} sections and {len(exhibits_data)} exhibits!'))

