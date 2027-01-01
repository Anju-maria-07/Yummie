import json
from pathlib import Path

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.core.files import File

from foodspots.models import FoodSpot
from posts.models import Post, PostLike,YumIt,Comment,CommentLike,PostMedia
from connections.models import Follow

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

        demo_images_dir=(
            Path(__file__).resolve().parents[3]
            /'demo_data'
            /'images'
            /'yummie_demo_images'
        )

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

        food_spots = {}

        for spot_data in data['food_spots']:

            food_spot, created = FoodSpot.objects.get_or_create(
                name=spot_data['name'],
                defaults={
                    'address': spot_data['address']
                }
            )

            food_spots[spot_data['key']] = food_spot

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Foodspot {food_spot.name} created successfully!"
                    )
                )

            else:
                self.stdout.write(
                    f"Foodspot {food_spot.name} already exists!"
                )

        self.stdout.write(
            self.style.SUCCESS('All Foodspots processed!')
        )

        posts = {}

        for post_data in data['posts']:

            post, created = Post.objects.get_or_create(
                user=users[post_data['user']],
                food_spot=food_spots[post_data['food_spot']],
                dish_name=post_data['dish_name'],
                defaults={
                    'description':post_data['description']
                }
            )

            posts[post_data['key']]=post

            if created:

                self.stdout.write(
                    self.style.SUCCESS(
                    f"Post {post.dish_name} created successfully!"
                    )
                )
            else:

                self.stdout.write(
                    f"post {post.dish_name} already exists!"
                )

        self.stdout.write(
            self.style.SUCCESS('All posts processed')
        )

        for post_data in data['posts']:
            post=posts[post_data['key']]

            for index, media_data in enumerate(post_data['media']):
                filename=media_data['filename']

                if not filename:
                    continue

                source_path=demo_images_dir / filename

                if not source_path.exists():
                    self.stdout.write(
                        self.style.WARNING(f"Image not found:{filename}")
                    )
                    continue

                media,created=PostMedia.objects.get_or_create(
                    post=post,
                    order=index,
                    defaults={
                        'media_type': media_data['media_type']
                    }
                )

                if not media.file:
                    with open(source_path, 'rb') as image_file:
                        media.media_type=media_data['media_type']
                        media.file.save(
                            filename,
                            File(image_file),
                            save=True
                        )

                    self.stdout.write(
                        f"Media processed for {post.dish_name}:{filename}"
                    )

        self.stdout.write(
            self.style.SUCCESS("All post images processed!")
        )

        # CREATE FOLLOW RELATIONSHIP

        for follow_data in data['follows']:

            follow, created = Follow.objects.get_or_create(

                follower=users[follow_data['follower']],
                following = users[follow_data['following']]
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"{follow.follower.username} now follows"
                        f"{follow.following.username}"
                    )
                )

            else:
                self.stdout.write(
                    f"{follow.follower.username} already follows"
                    f"{follow.following.username}"
                )

        self.stdout.write(
            self.style.SUCCESS('All follow relationships processed')
        )

        for like_data in data['likes']:

            like,created = PostLike.objects.get_or_create(
                user=users[like_data['user']],
                post=posts[like_data['post']]
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"{like.user.username} liked {like.post.dish_name}!"
                    )
                )
            else:
                self.stdout.write(
                    f"{like.user.username} already liked {like.post.dish_name}!"
                )

        self.stdout.write(
            self.style.SUCCESS("all post likes processed!")
        )

        for yumit_data in data['yum_its']:

            yumit, created=YumIt.objects.get_or_create(
                user=users[yumit_data['user']],
                post=posts[yumit_data['post']]
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"{yumit.user.username} wants to try "
                        f"{yumit.post.dish_name}!"
                    )
                )
            else:
                self.stdout.write(
                    f"{yumit.user.username} already yumited "
                    f"{yumit.post.dish_name}!"
                )

        self.stdout.write(
            self.style.SUCCESS("All yumits processed!")
        )

        comments={}

        for comment_data in data['comments']:

            comment, created=Comment.objects.get_or_create(
                user=users[comment_data['user']],
                post=posts[comment_data['post']],
                content=comment_data['content']
            )

            comments[comment_data['key']] = comment

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"{comment.user.username} commented on"
                        f"{comment.post.dish_name}!"
                    )
                )
            else:
                self.stdout.write(
                    f"Comment by {comment.user.username} already exists!"
                )

        self.stdout.write(
            self.style.SUCCESS("All comments processed!")
        )

        for like_data in data['comment_likes']:

            comment_like,created=CommentLike.objects.get_or_create(
                user=users[like_data['user']],
                comment=comments[like_data['comment']]
            )

            if created:
                self.stdout.write(
                    f"{comment_like.user.username} liked a comment!"
                )
            else:
                self.stdout.write(
                    f"{comment_like.user.username} already likes this comment"
                )

        self.stdout.write('All comment likes processed!')


        for reply_data in data['replies']:

            reply, created = Comment.objects.get_or_create(
                user=users[reply_data['user']],
                post=posts[reply_data['post']],
                content=reply_data['content'],
                reply_to=comments[reply_data['reply_to']]
            )

            comments[reply_data['key']] = reply

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        F"rEPLY BY {reply.user.username} created!"
                    )
                )
            else:
                self.stdout.write(
                    f"Reply by {reply.user.username} already exists!"
                )

        self.stdout.write(
            self.style.SUCCESS('All comment replies processed!')
        )
