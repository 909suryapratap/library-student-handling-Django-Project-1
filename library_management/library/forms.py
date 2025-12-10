from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'seat_number', 'fee', 'joining_date', 'is_fee_paid']

    def clean_seat_number(self):
        seat_number =self.cleaned_data['seat_number']
        if Student.objects.filter(seat_number=seat_number).exists():
            raise forms.ValidationError("This seat number is already taken. Please choose another one or update the existing student.")
        return seat_number    


