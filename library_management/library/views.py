from django.shortcuts import render, get_object_or_404, redirect
from .models import Student
from .forms import StudentForm
from django.utils import timezone
from datetime import timedelta
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json


def student_list(request):
    seat_count = request.session.get('seat_count', 100)

    students = Student.objects.all()
    seats = range(1, seat_count + 1)

    return render(request, 'library/student_list.html', {'students':students,'seats':seats, 'seat_count': seat_count})

def student_details(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if student.renewal_date and timezone.now().date() >= student.renewal_date + timedelta(days=30):
        student.is_fee_paid = False
        student.save()
    return render(request, 'library/student_detail.html', {'student':student,})

def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        if 'confirm_delete' in request.POST:
            student.delete()
            return redirect('student_list')
        else:
            return render(request, 'library/confirm_delete.html', {'student' : student})
    else:
        return render(request, 'library/student_detail.html', {'student': student})    


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
            form = StudentForm()
    return render(request, 'library/add_student.html', {'form': form})    

def mark_fee_paid(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == "POST":
        student.is_fee_paid = True
        student.renewal_date = timezone.now().date()
        student.save()
        return redirect('student_details',student_id=student.id)
    return redirect('student_details', student_id=student.id)

def check_seat(request, seat_number):
    exists = Student.objects.filter(seat_number=seat_number).exists()
    return JsonResponse({'exists':exists})

seat_count = 100

@csrf_exempt
def update_seat_count(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Invalid method'}, status=405)
    data = json.loads(request.body.decode('utf-8'))
    action = data.get('action')

    seat_count = request.session.get('seat_count', 100)

    if action == 'increase':
        seat_count += 1
    elif action == 'decrease' and seat_count > 1:
        seat_count -= 1
    request.session['seat_count'] = seat_count

    return JsonResponse({'seat_count': seat_count})        