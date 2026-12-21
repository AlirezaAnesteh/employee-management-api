from django.db import models
from departments.models import Department
from django.core.validators import MinValueValidator



class Employee (models.Model):

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    salary = models.DecimalField(max_digits=10,decimal_places=2,)
    hire_date = models.DateField()
    is_active = models.BooleanField(default=True)
    department=models.ForeignKey(Department,on_delete=models.PROTECT,related_name="employees",validators=[MinValueValidator(0.01)])

    class Meta:
        ordering = ["last_name", "first_name"]
        verbose_name = "Employee"
        verbose_name_plural = "Employees"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

