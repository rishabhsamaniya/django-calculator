from django.shortcuts import render

# Create your views here.

def home(request):
    result = None

    if request.method == "POST":
        num1 = float(request.POST.get("num1"))
        num2 = float(request.POST.get("num2"))
        op = request.POST.get("operation")

        if op == "add":
            result = num1 + num2
        elif op == "sub":
            result = num1 - num2
        elif op == "mul":
            result = num1 * num2
        elif op == "div":
            result = num1 / num2

    
    return render(request, "calculator/index.html", {"result": result})
    

