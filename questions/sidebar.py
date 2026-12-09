from datetime import timedelta

from dateutil.relativedelta import relativedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.db.models import Count, Max, Q
from django.utils import timezone

from .models import Answer, Question, Tag


def popular_tags():
    cutoff = timezone.now() - relativedelta(months=3)
    return list(
        Tag.objects.annotate(
            recent_questions=Count('questions', filter=Q(questions__created_at__gte=cutoff)),
        ).filter(recent_questions__gt=0).order_by('-recent_questions', 'name')[:10]
    )


def best_members():
    cutoff = timezone.now() - timedelta(days=7)
    ratings = {}
    for model in (Question, Answer):
        leaders = (
            model.objects.filter(created_at__gte=cutoff).with_rating()
            .values('author_id').annotate(best=Max('rating'))
            .order_by('-best', 'author_id').values_list('author_id', 'best')[:10]
        )
        for user_id, score in leaders:
            ratings[user_id] = max(score, ratings.get(user_id, score))
    ids = sorted(ratings, key=lambda uid: (-ratings[uid], uid))[:10]
    users = get_user_model().objects.select_related('profile').in_bulk(ids)
    return [users[uid] for uid in ids if uid in users]


def refresh_sidebar(key, load):
    items = load()
    cache.set(key, items, timeout=settings.SIDEBAR_REFRESH_SECONDS * 3)
    return items


def cached_sidebar(key, load):
    items = cache.get(key)
    return refresh_sidebar(key, load) if items is None else items
