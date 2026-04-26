from django.shortcuts import render, redirect
from .forms import FichaBotoxForm

def ficha_botox(request):
    if request.method == 'POST':
        form = FichaBotoxForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('sucesso')
    else:
        form = FichaBotoxForm()

    return render(request, 'ficha_botox.html', {'form': form})

def sucesso(request):
    return render(request, 'sucesso.html')