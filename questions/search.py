import re

from django.contrib.postgres.search import SearchQuery, SearchRank, SearchVector


def question_vector():
    return SearchVector('title', 'text', config='russian')


def search_questions(questions, term):
    words = re.findall(r'[^\W_]+', term)[:8]
    if not words:
        return questions.none()
    query = SearchQuery(' & '.join(f'{word}:*' for word in words), config='russian', search_type='raw')
    vector = question_vector()
    return (
        questions.alias(search_vector=vector)
        .filter(search_vector=query)
        .annotate(relevance=SearchRank(vector, query))
        .order_by('-relevance', '-pk')
    )
