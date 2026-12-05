from django import forms
from datetime import date

from .models import Student
from academics.models import GradeLevel


class StudentRegistrationForm(forms.ModelForm):

    grade = forms.ModelChoiceField(
        queryset=GradeLevel.objects.filter(
            capacity__gt=0
        ).order_by("number"),
        empty_label="Select Grade"
    )

    class Meta:
        model = Student
        fields = [
            "first_name",
            "last_name",
            "date_of_birth",
        ]

        widgets = {
            "date_of_birth": forms.DateInput(
                attrs={"type": "date"}
            )
        }

    def clean_date_of_birth(self):
        dob = self.cleaned_data["date_of_birth"]

        if dob > date.today():
            raise forms.ValidationError(
                "Date of birth cannot be in the future."
            )

        return dob

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"