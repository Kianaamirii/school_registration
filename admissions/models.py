from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError


class Student(models.Model):

    guardian = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="students"
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Application(models.Model):

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    student = models.ForeignKey(
        Student,
        on_delete=models.PROTECT,
        related_name="applications"
    )

    grade = models.ForeignKey(
        "academics.GradeLevel",
        on_delete=models.PROTECT
    )

    academic_year = models.ForeignKey(
        "academics.AcademicYear",
        on_delete=models.PROTECT
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    submitted_at = models.DateTimeField(auto_now_add=True)
    admin_note = models.TextField(blank=True)

    class Meta:
        ordering = ["-submitted_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["student", "academic_year"],
                name="one_application_per_student_year"
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.status}"

    def clean(self):
        super().clean()

        if (
            self.status == self.Status.APPROVED
            and self.grade_id
            and self.academic_year_id
        ):
            approved_count = Application.objects.filter(
                grade=self.grade,
                academic_year=self.academic_year,
                status=self.Status.APPROVED
            ).exclude(
                pk=self.pk
            ).count()

            if approved_count >= self.grade.capacity:
                raise ValidationError({
                    "status": "This grade is full. "
                              "Cannot approve more students."
                })