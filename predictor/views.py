from django.shortcuts import render
from .ml_model import predict_salary
from .models import SalaryPrediction

def home(request):
    if request.method == 'POST':
        exp = float(request.POST.get('Experience'))
        salary = predict_salary(exp)[0][0]   # because y was 2D

        SalaryPrediction.objects.create(
            MOE=exp,
            PS=salary
        )

        return render(request, 'result.html', {
            'exp': exp,
            'salary': salary
        })

    return render(request, 'home.html')


def history(request):
    records = SalaryPrediction.objects.all().order_by('-created_at')
    return render(request, 'history.html', {'records': records})
