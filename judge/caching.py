from django.core.cache import cache

COMMON_NAME_MAP_KEY = 'lang:cn_map'
MISC_CONFIG_KEY = 'misc_config'


def user_complete_key(user_id):
    return 'user_complete:%d' % user_id


def user_attempted_key(user_id):
    return 'user_attempted:%d' % user_id


def contest_complete_key(participation_id):
    return 'contest_complete:%d' % participation_id


def contest_attempted_key(participation_id):
    return 'contest_attempted:%d' % participation_id


def problem_feed_key(problem_id):
    return 'problem_feed:%d' % problem_id


def comment_feed_key(comment_id):
    return 'comment_feed:%d' % comment_id


def blog_feed_key(post_id):
    return 'blog_feed:%d' % post_id


def blog_slug_key(post_id):
    return 'blog_slug:%s' % post_id


def problem_time_limits_key(problem_id):
    return 'problem_tls:%d' % problem_id


def problem_memory_limits_key(problem_id):
    return 'problem_mls:%d' % problem_id


def problem_meta_key(problem_id, language):
    return 'generated-meta-problem:%s:%d' % (language, problem_id)


def contest_meta_key(contest_id):
    return 'generated-meta-contest:%d' % contest_id


def clear_user_problems(user_id):
    cache.delete_many([user_complete_key(user_id), user_attempted_key(user_id)])


def finished_submission(sub):
    keys = [user_complete_key(sub.user_id), user_attempted_key(sub.user_id)]
    if hasattr(sub, 'contest'):
        participation = sub.contest.participation
        keys += [contest_complete_key(participation.id)]
        keys += [contest_attempted_key(participation.id)]
    cache.delete_many(keys)
