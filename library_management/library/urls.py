from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('add/', views.add_student, name='add_student'),
    path('delete/<int:student_id>/', views.delete_student, name='delete_student'),
    path('details/<int:student_id>/',views.student_details, name='student_details'),
    path('mark_fee_paid/<int:student_id>/', views.mark_fee_paid, name='mark_fee_paid'),
    path('check-seat/<int:seat_number>/',views.check_seat, name='check_seat'),
    path('update-seat-count/',views.update_seat_count, name='update_seat_count'),
]