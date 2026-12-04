from django.shortcuts import render
from .forms import RelocationCostForm
from .calculations import calculate_two_year_assignment


def home(request):
    results = None
    if request.method == "POST":
        form = RelocationCostForm(request.POST)
        if form.is_valid():
            results = calculate_two_year_assignment(form.cleaned_data)
    else:
        form = RelocationCostForm()
    return render(request, "calculator/index.html", {"form": form, "results": results})
