import json
from datetime import datetime

from django.db.models import Sum
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import FinanceUser, FinancialRecord


ROLES = {"viewer", "analyst", "admin"}
RECORD_TYPES = {"income", "expense"}


def get_role_error(request, allowed_roles):
	role = (request.headers.get("X-Role") or "").strip().lower()
	if not role:
		return None, JsonResponse({"error": "X-Role header is required"}, status=400)
	if role not in ROLES:
		return None, JsonResponse({"error": "Invalid role"}, status=400)
	if role not in allowed_roles:
		return role, JsonResponse({"error": "Permission denied"}, status=403)
	return role, None


def parse_json_body(request):
	if not request.body:
		return None, JsonResponse({"error": "JSON body is required"}, status=400)
	try:
		data = json.loads(request.body.decode("utf-8"))
	except json.JSONDecodeError:
		return None, JsonResponse({"error": "Invalid JSON"}, status=400)
	if not isinstance(data, dict):
		return None, JsonResponse({"error": "JSON body must be an object"}, status=400)
	return data, None


def parse_date(value):
	try:
		return datetime.strptime(value, "%Y-%m-%d").date()
	except ValueError:
		return None


def validate_user_input(data):
	errors = {}
	cleaned = {}

	name = str(data.get("name", "")).strip()
	if not name:
		errors["name"] = "is required"
	else:
		cleaned["name"] = name

	role = str(data.get("role", "")).strip().lower()
	if role not in ROLES:
		errors["role"] = "must be viewer, analyst, or admin"
	else:
		cleaned["role"] = role

	return errors, cleaned


def validate_record_input(data, partial=False):
	errors = {}
	cleaned = {}

	if not partial:
		for field in ["user_id", "amount", "type", "category", "date"]:
			if field not in data:
				errors[field] = "is required"

	if "user_id" in data:
		try:
			user_id = int(data["user_id"])
			if user_id <= 0:
				errors["user_id"] = "must be a positive integer"
			else:
				user = FinanceUser.objects.filter(id=user_id).first()
				if not user:
					errors["user_id"] = "user not found"
				else:
					cleaned["user"] = user
		except (TypeError, ValueError):
			errors["user_id"] = "must be an integer"

	if "amount" in data:
		try:
			amount = float(data["amount"])
			if amount <= 0:
				errors["amount"] = "must be greater than 0"
			else:
				cleaned["amount"] = amount
		except (TypeError, ValueError):
			errors["amount"] = "must be a number"

	if "type" in data:
		value = str(data["type"]).strip().lower()
		if value not in RECORD_TYPES:
			errors["type"] = "must be income or expense"
		else:
			cleaned["type"] = value

	if "category" in data:
		value = str(data["category"]).strip()
		if not value:
			errors["category"] = "cannot be empty"
		else:
			cleaned["category"] = value

	if "date" in data:
		value = str(data["date"]).strip()
		parsed = parse_date(value)
		if not parsed:
			errors["date"] = "must be YYYY-MM-DD"
		else:
			cleaned["date"] = parsed

	if "notes" in data:
		if data["notes"] is None:
			cleaned["notes"] = ""
		else:
			cleaned["notes"] = str(data["notes"]).strip()
	elif not partial:
		cleaned["notes"] = ""

	return errors, cleaned


def user_to_dict(user):
	return {
		"id": user.id,
		"name": user.name,
		"role": user.role,
	}


def record_to_dict(record):
	return {
		"id": record.id,
		"user_id": record.user_id,
		"user_name": record.user.name if record.user else None,
		"amount": float(record.amount),
		"type": record.entry_type,
		"category": record.category,
		"date": record.date.isoformat(),
		"notes": record.notes,
	}


def home(request):
	if request.method != "GET":
		return JsonResponse({"error": "Method not allowed"}, status=405)
	return JsonResponse({"message": "Finance backend running"}, status=200)


@csrf_exempt
def users(request):
	_, error = get_role_error(request, {"admin"})
	if error:
		return error

	if request.method == "GET":
		data = [user_to_dict(user) for user in FinanceUser.objects.all().order_by("id")]
		return JsonResponse(data, safe=False, status=200)

	if request.method == "POST":
		body, parse_error = parse_json_body(request)
		if parse_error:
			return parse_error

		errors, cleaned = validate_user_input(body)
		if errors:
			return JsonResponse({"errors": errors}, status=400)

		user = FinanceUser.objects.create(name=cleaned["name"], role=cleaned["role"])
		return JsonResponse(user_to_dict(user), status=201)

	return JsonResponse({"error": "Method not allowed"}, status=405)


@csrf_exempt
def records(request):
	if request.method == "GET":
		role, error = get_role_error(request, {"viewer", "analyst", "admin"})
		if error:
			return error

		record_type = (request.GET.get("type") or "").strip().lower()
		category = (request.GET.get("category") or "").strip()
		start_date_text = (request.GET.get("start_date") or "").strip()
		end_date_text = (request.GET.get("end_date") or "").strip()

		if role == "viewer" and (record_type or category or start_date_text or end_date_text):
			return JsonResponse({"error": "Viewer can only view unfiltered records"}, status=403)

		queryset = FinancialRecord.objects.select_related("user").all()

		if record_type:
			if record_type not in RECORD_TYPES:
				return JsonResponse({"error": "type must be income or expense"}, status=400)
			queryset = queryset.filter(entry_type=record_type)

		if category:
			queryset = queryset.filter(category__icontains=category)

		start_date = None
		if start_date_text:
			start_date = parse_date(start_date_text)
			if not start_date:
				return JsonResponse({"error": "start_date must be YYYY-MM-DD"}, status=400)
			queryset = queryset.filter(date__gte=start_date)

		end_date = None
		if end_date_text:
			end_date = parse_date(end_date_text)
			if not end_date:
				return JsonResponse({"error": "end_date must be YYYY-MM-DD"}, status=400)
			queryset = queryset.filter(date__lte=end_date)

		if start_date and end_date and start_date > end_date:
			return JsonResponse({"error": "start_date cannot be after end_date"}, status=400)

		data = [record_to_dict(record) for record in queryset.order_by("-date", "-id")]
		return JsonResponse(data, safe=False, status=200)

	if request.method == "POST":
		_, error = get_role_error(request, {"admin"})
		if error:
			return error

		body, parse_error = parse_json_body(request)
		if parse_error:
			return parse_error

		errors, cleaned = validate_record_input(body, partial=False)
		if errors:
			return JsonResponse({"errors": errors}, status=400)

		record = FinancialRecord.objects.create(
			user=cleaned["user"],
			amount=cleaned["amount"],
			entry_type=cleaned["type"],
			category=cleaned["category"],
			date=cleaned["date"],
			notes=cleaned["notes"],
		)
		return JsonResponse(record_to_dict(record), status=201)

	return JsonResponse({"error": "Method not allowed"}, status=405)


@csrf_exempt
def record_detail(request, record_id):
	_, error = get_role_error(request, {"admin"})
	if error:
		return error

	try:
		record = FinancialRecord.objects.select_related("user").get(id=record_id)
	except FinancialRecord.DoesNotExist:
		return JsonResponse({"error": "Record not found"}, status=404)

	if request.method == "PUT":
		body, parse_error = parse_json_body(request)
		if parse_error:
			return parse_error

		errors, cleaned = validate_record_input(body, partial=True)
		if errors:
			return JsonResponse({"errors": errors}, status=400)
		if not cleaned:
			return JsonResponse({"error": "No valid fields provided"}, status=400)

		if "amount" in cleaned:
			record.amount = cleaned["amount"]
		if "user" in cleaned:
			record.user = cleaned["user"]
		if "type" in cleaned:
			record.entry_type = cleaned["type"]
		if "category" in cleaned:
			record.category = cleaned["category"]
		if "date" in cleaned:
			record.date = cleaned["date"]
		if "notes" in cleaned:
			record.notes = cleaned["notes"]

		record.save()
		return JsonResponse(record_to_dict(record), status=200)

	if request.method == "DELETE":
		record.delete()
		return JsonResponse({"message": "Record deleted"}, status=200)

	return JsonResponse({"error": "Method not allowed"}, status=405)


def summary(request):
	if request.method != "GET":
		return JsonResponse({"error": "Method not allowed"}, status=405)

	_, error = get_role_error(request, {"viewer", "analyst", "admin"})
	if error:
		return error

	income = FinancialRecord.objects.filter(entry_type="income").aggregate(total=Sum("amount"))["total"] or 0
	expense = FinancialRecord.objects.filter(entry_type="expense").aggregate(total=Sum("amount"))["total"] or 0
	recent = FinancialRecord.objects.select_related("user").all().order_by("-date", "-id")[:5]

	data = {
		"total_income": round(float(income), 2),
		"total_expenses": round(float(expense), 2),
		"current_balance": round(float(income) - float(expense), 2),
		"recent_activity": [record_to_dict(record) for record in recent],
	}
	return JsonResponse(data, status=200)


def summary_details(request):
	if request.method != "GET":
		return JsonResponse({"error": "Method not allowed"}, status=405)

	_, error = get_role_error(request, {"analyst", "admin"})
	if error:
		return error

	all_records = FinancialRecord.objects.select_related("user").all().order_by("-date", "-id")

	category_map = {}
	month_map = {}

	for record in all_records:
		amount = float(record.amount)

		category_key = (record.category, record.entry_type)
		if category_key not in category_map:
			category_map[category_key] = 0.0
		category_map[category_key] += amount

		month_key = record.date.strftime("%Y-%m")
		if month_key not in month_map:
			month_map[month_key] = {"month": month_key, "income": 0.0, "expense": 0.0}
		if record.entry_type == "income":
			month_map[month_key]["income"] += amount
		else:
			month_map[month_key]["expense"] += amount

	category_breakdown = []
	for category, record_type in sorted(category_map.keys()):
		category_breakdown.append(
			{
				"category": category,
				"type": record_type,
				"total": round(category_map[(category, record_type)], 2),
			}
		)

	monthly_totals = []
	for month in sorted(month_map.keys(), reverse=True):
		income = round(month_map[month]["income"], 2)
		expense = round(month_map[month]["expense"], 2)
		monthly_totals.append(
			{
				"month": month,
				"income": income,
				"expense": expense,
				"balance": round(income - expense, 2),
			}
		)

	return JsonResponse(
		{
			"category_breakdown": category_breakdown,
			"monthly_totals": monthly_totals,
		},
		status=200,
	)
