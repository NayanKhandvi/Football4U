"""
Football 4U — Custom template filters
"""

from django import template

register = template.Library()


@register.filter
def split_paragraphs(text):
    """Split a block of text into paragraphs on blank lines."""
    if not text:
        return []
    return [p.strip() for p in text.split('\n\n') if p.strip()]
