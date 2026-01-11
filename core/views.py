from django.shortcuts import render

from core.forms import form_model
from django.shortcuts import render, redirect
def simple(request):
    if request.method =='POST':
        form = form_model(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thanks')
    else:
        form = form_model()
    return render(request, 'core/feedback.html', {'form': form})
