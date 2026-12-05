from django.db import models


class GradeLevel(models.Model):
    number = models.PositiveSmallIntegerField(unique=True)
    capacity = models.PositiveSmallIntegerField(default=30)

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return f"Grade {self.number}"


class AcademicYear(models.Model):
    name = models.CharField(max_length=9, unique=True)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return self.name
