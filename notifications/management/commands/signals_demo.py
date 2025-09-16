from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.db import connection, reset_queries
from django.utils import timezone

from notifications.models import Post, Tag


class Command(BaseCommand):
    help = "Demonstrate Django signals in action"

    def handle(self, *args, **options):
        reset_queries()

        post = Post.objects.create(title="My First Post", content="Hello World!")
        self.stdout.write(self.style.SUCCESS(f"Created Post: {post.title}, slug={post.slug}"))


        user = User.objects.create_user(username="testuser", email="test@example.com", password="pass123")
        self.stdout.write(self.style.SUCCESS(f"Created User: {user.username}"))


        tag1 = Tag.objects.create(name="Django")
        tag2 = Tag.objects.create(name="Signals")
        post.tags.add(tag1, tag2)
        post.tags.remove(tag1)


        post.delete()
        self.stdout.write(self.style.WARNING(f"Deleted Post '{post.title}', backup created."))

        for query in connection.queries:
            self.stdout.write(query["sql"])
