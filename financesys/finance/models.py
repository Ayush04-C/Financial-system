from django.db import models


class FinanceUser(models.Model):
	ROLE_CHOICES = [
		("viewer", "viewer"),
		("analyst", "analyst"),
		("admin", "admin"),
	]

	name = models.CharField(max_length=100)
	role = models.CharField(max_length=20, choices=ROLE_CHOICES)

	def __str__(self):
		return f"{self.name} ({self.role})"


class FinancialRecord(models.Model):
	TYPE_CHOICES = [
		("income", "income"),
		("expense", "expense"),
	]

	user = models.ForeignKey(FinanceUser, on_delete=models.SET_NULL, null=True, blank=True, related_name="records")
	amount = models.DecimalField(max_digits=12, decimal_places=2)
	entry_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
	category = models.CharField(max_length=100)
	date = models.DateField()
	notes = models.TextField(blank=True, default="")

	def __str__(self):
		return f"{self.entry_type} - {self.amount}"
