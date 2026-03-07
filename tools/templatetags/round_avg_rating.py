from django import template

register = template.Library()

@register.filter(name='round')
def round_avg_rating(avg_rating) -> str:
    return f'{avg_rating:.2f}'