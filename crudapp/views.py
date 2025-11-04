from django.shortcuts import render, redirect, get_object_or_404
from .models import Person
from .forms import PersonForm

def index(request):
    people = Person.objects.all()
    return render(request, 'crudapp/index.html', {'people': people})

def create(request):
    if request.method == 'POST':
        form = PersonForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = PersonForm()
    return render(request, 'crudapp/form.html', {'form': form})

def update(request, pk):
    person = get_object_or_404(Person, pk=pk)
    form = PersonForm(request.POST or None, request.FILES or None, instance=person)
    if form.is_valid():
        form.save()
        return redirect('index')
    return render(request, 'crudapp/form.html', {'form': form})

def delete(request, pk):
    person = get_object_or_404(Person, pk=pk)
    if request.method == 'POST':
        person.delete()
        return redirect('index')
    return render(request, 'crudapp/delete.html', {'person': person})
