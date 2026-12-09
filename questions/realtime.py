from datetime import timedelta

import jwt
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET

from .models import Answer


@require_GET
@never_cache
def connection_token(request):
    if not settings.CENTRIFUGO_CLIENT_TOKEN_HMAC_SECRET_KEY:
        return JsonResponse({'error': 'Уведомления недоступны.'}, status=503)
    user = request.user
    token = jwt.encode(
        {
            'sub': str(user.pk) if user.is_authenticated else 'guest',
            'exp': timezone.now() + timedelta(hours=1),
        },
        settings.CENTRIFUGO_CLIENT_TOKEN_HMAC_SECRET_KEY, algorithm='HS256',
    )
    return JsonResponse({'token': token})


@require_GET
@never_cache
def answer_fragment(request, question_id, answer_id):
    answers = Answer.objects.select_related('author__profile', 'question')
    answer = get_object_or_404(
        answers.with_rating().with_user_vote(request.user), pk=answer_id, question_id=question_id,
    )
    return render(request, 'questions/includes/answer_card.html', {
        'answer': answer, 'question': answer.question,
    })
