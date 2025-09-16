import logging
from django.db.models.signals import pre_save, post_save, pre_delete, m2m_changed
from django.dispatch import receiver
from django.utils.text import slugify
from django.utils import timezone
from django.contrib.auth.models import User

from .models import Post, DeletedPost

logger = logging.getLogger(__name__)

@receiver(pre_save, sender=Post)
def generate_slug(sender, instance, **kwargs):
    if not instance.slug:
        instance.slug = slugify(instance.title)
        logger.info(f"Slug auto-generated for Post: {instance.slug}")


def send_welcome_email(user_email):
    print(f"Sending welcome email to {user_email}...")  # Dummy function


@receiver(post_save, sender=User)
def welcome_new_user(sender, instance, created, **kwargs):
    if created:
        send_welcome_email(instance.email)



@receiver(pre_delete, sender=Post)
def backup_deleted_post(sender, instance, **kwargs):
    DeletedPost.objects.create(
        title=instance.title,
        slug=instance.slug,
        content=instance.content,
    )
    logger.info(f"Backup created for deleted post: {instance.title}")



@receiver(m2m_changed, sender=Post.tags.through)
def track_tag_changes(sender, instance, action, pk_set, **kwargs):
    now = timezone.now()
    if action == "pre_add":
        logger.info(f"[{now}] Adding tags {pk_set} to Post '{instance.title}'")
    elif action == "post_remove":
        logger.info(f"[{now}] Removed tags {pk_set} from Post '{instance.title}'")
