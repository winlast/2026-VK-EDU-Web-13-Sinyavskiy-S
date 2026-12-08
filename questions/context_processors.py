from .sidebar import best_members, cached_sidebar, popular_tags


def sidebar(request):
    return {
        'popular_tags': cached_sidebar('sidebar:tags', popular_tags),
        'best_members': cached_sidebar('sidebar:members', best_members),
    }
