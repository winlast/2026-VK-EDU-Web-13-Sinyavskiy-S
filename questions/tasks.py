import json
from urllib.error import URLError
from urllib.request import Request, urlopen

from celery import shared_task
from django.conf import settings
from django.core.mail import EmailMessage
from django.urls import reverse

from .models import Answer
from .sidebar import best_members, popular_tags, refresh_sidebar


@shared_task(ignore_result=True)
def refresh_popular_tags():
    refresh_sidebar('sidebar:tags', popular_tags)


@shared_task(ignore_result=True)
def refresh_best_members():
    refresh_sidebar('sidebar:members', best_members)


@shared_task(ignore_result=True, autoretry_for=(URLError, TimeoutError), retry_backoff=True)
def publish_answer(answer_id):
    answer = Answer.objects.filter(pk=answer_id).values('question_id').first()
    if answer is None:
        return
    qid = answer['question_id']
    payload = {
        'channel': f'questions:{qid}',
        'data': {
            'answer_id': answer_id,
            'url': reverse('answer-fragment', args=[qid, answer_id]),
        },
    }
    request = Request(
        settings.CENTRIFUGO_API_URL, data=json.dumps(payload).encode(),
        headers={'Content-Type': 'application/json', 'X-API-Key': settings.CENTRIFUGO_HTTP_API_KEY},
    )
    with urlopen(request, timeout=4) as response:
        result = json.load(response)
    if 'error' in result:
        raise RuntimeError(f"Centrifugo: {result['error']['message']}")


@shared_task(ignore_result=True)
def notify_question_author(answer_id, question_url):
    answer = Answer.objects.select_related('question__author').filter(pk=answer_id).first()
    if answer is not None and answer.question.author.email:
        EmailMessage(
            'Новый ответ на BMSTU Forum',
            f'На вопрос «{answer.question.title}» появился ответ.\n\n{question_url}',
            to=[answer.question.author.email],
        ).send()
