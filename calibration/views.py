from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .ml_model import generate_bsfc_map

def index(request):
    return render(request, 'calibration/index.html')

def generate(request):
    if request.method == 'POST':
        displacement = float(request.POST.get('displacement', 150))
        horsepower   = float(request.POST.get('horsepower',   120))
        weight       = float(request.POST.get('weight',       2800))
        cylinders    = int(request.POST.get('cylinders',      4))

        result = generate_bsfc_map(displacement, horsepower, weight, cylinders)
        return render(request, 'calibration/result.html', {'result': result})

    return render(request, 'calibration/index.html')