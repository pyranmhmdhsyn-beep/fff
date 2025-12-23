from django import template
from articles.utils import to_jalali

register = template.Library()

@register.filter(name="to_jalali")
def to_jalali_filter(value):
    return to_jalali(value)
