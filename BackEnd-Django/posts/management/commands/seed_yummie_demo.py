import json
from pathlib import Path

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):

    def handle(self,*args,**options):
        self.stdout.write('Starting yummie demo data creation ...')

        seed_file=(
            Path(__file__).resolve().parents[3]
            /'demo_data'
            /'yummie_demo_seed_data_v2.json'
        )

        with open(seed_file,'r', encoding='utf-8') as file:
            data=json.load(file)

        User=get_user_model()

        users={}

        for user_data in data['users']:

            user,created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email':user_data['email'],
                    'first_name':user_data['first_name'],
                    'last_name':user_data['last_name'],
                }
            )  

            if created:
                user.set_password(data['default_demo_password'])
                user.save()

            users[user_data['key']]=user

            self.stdout.write(
                self.style.SUCCESS(f"User {user.username} processed successfully!")
                )

        self.stdout.write(
            self.style.SUCCESS(
                'All demo users processsed!'
                )
            )

        self.stdout.write('JSON file loaded successfully!')
        self.stdout.write(f"Number of users: {len(data['users'])}")