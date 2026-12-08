from django.shortcuts import render, redirect
from .models import Employee
from .forms import EmployeeForm
from .ai_assistant import ask_ai
from django.db.models import Count, Avg, Sum, Max
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee_list.html', {'employees': employees})
def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
        return render(request, 'employee_form.html', {'form': form})
def employee_update(request, id):
    employee = Employee.objects.get(id=id)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employee_form.html', {'form': form})
def employee_delete(request, id):
    employee = Employee.objects.get(id=id)
    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')
    return render(request, 'employee_confirm_delete.html', {'employee': employee})
def ai_chat(request):
    answer = ""
    total_employees = Employee.objects.count()
    employee_data = list(Employee.objects.values(
        'employee_name', 'department', 'salary'
    ))
    highest_paid = Employee.objects.order_by('-salary').first()
    if request.method == "POST":
        prompt = request.POST.get("prompt", "")
        if prompt.strip().lower() in ["hello", "hi", "hey"]:
            answer = "Hello! Welcome to AI Employee Assistant. How can I help you?"
        else:
            question = prompt.strip().lower()

            if ("how many" in question or "count" in question or "number of" in question) and "employee" in question:
                answer = f"There are {Employee.objects.count()} employees in the company."

            elif "highest" in question or "maximum salary" in question:
                top = Employee.objects.order_by("-salary").first()
                if top:
                    answer = f"The highest-paid employee is {top.employee_name}, with a salary of ₹{top.salary}."
                else:
                    answer = "No employee records found."
            else:
                context = f"""
                Total employees: {total_employees}
                Employee records: {employee_data}
                Highest-paid employee: {highest_paid.employee_name if highest_paid else 'No employees'}
                """
                answer = ask_ai(
                    context
                    + "\nAnswer using only the database information."
                    + "\nDo not invent employee details."
                    + "\nUser question: " + prompt
                )
    return render(request, "ai_chat.html", {"answer": answer})
