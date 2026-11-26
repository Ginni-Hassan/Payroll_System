from django.db import models


class Payroll(models.Model):
    payroll_name = models.CharField(max_length=100, verbose_name="Payroll Name")
    dep_name = models.CharField(max_length=100, verbose_name="Department Name")
    phone = models.CharField(max_length=20, verbose_name="Phone")
    salary = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Salary")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.payroll_name} - {self.dep_name}"

    class Meta:
        ordering = ['-created_at']


class Contact(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="First Name")
    last_name = models.CharField(max_length=100, verbose_name="Last Name")
    contact_number = models.CharField(max_length=20, verbose_name="Contact Number")
    email = models.EmailField(verbose_name="Email")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        ordering = ['-created_at']
