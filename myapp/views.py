from django.shortcuts import render, redirect, get_object_or_404
from .models import Person
def main(request):
    if request.POST:
        model = Person()
        model.first_name = request.POST.get('first_name','')
        model.last_name = request.POST.get('last_name','')
        model.company = request.POST.get('company', '')
        model.email = request.POST.get('email', '')
        model.phone = request.POST.get('area_code', '') + request.POST.get('phone', '')
        model.course_type = request.POST.get('course_type', '')
        model.subject = request.POST.get('subject', '')
        model.exist = request.POST.get('exist', '')
        model.save()
        return redirect('persons_list')
    return render(request,'index.html')

def persons_list(request):
    persons = Person.objects.all()
    return render(request, 'list.html', {'persons': persons})

def delete_person(request, pk):
    person = get_object_or_404(Person, id=pk)
    person.delete()
    return redirect('persons_list')

# def register(request):
#     if request.POST:

#         print(request.POST)
#     return render(request,'register.html')