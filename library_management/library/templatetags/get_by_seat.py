from django import template
register = template.Library()

@register.filter
def get_by_seat(students, seat_number):
    return students.filter(seat_number=seat_number).first()
