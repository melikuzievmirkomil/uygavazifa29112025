from django.shortcuts import render, get_object_or_404, redirect
from .models import OTM, Guruh, Student
from .forms import OTMForm, GuruhForm, StudentForm
def home(request):
    return render(request, "index.html", {
        'title': "Oliy ta'lim tizimi",
        'otm_list': OTM.objects.all(),
        'sidebar': 'otm',
        'page': 'home'
    })

def otm_detail(request, otm_id):
    otm=get_object_or_404(OTM, id=otm_id)
    guruhlar=Guruh.objects.filter(otm=otm)
    return render(request, "otm.html", {
        'title': otm.title,
        'current_otm': otm,          # chapda ko‘rsatish uchun
        'guruhlar': guruhlar,        # o‘ng tarafda guruhlar
    })

def guruh_detail(request, guruh_id):
    guruh=get_object_or_404(Guruh, id=guruh_id)
    studentlar=Student.objects.filter(guruh=guruh)
    return render(request, "guruh.html", {
        'current_guruh': guruh,      # chapda ko‘rsatish uchun
        'studentlar': studentlar,    # o‘ngda studentlar
    })

def student_detail(request, student_id):
    student=get_object_or_404(Student, id=student_id)
    return render(request, "student.html", {
        'current_student': student,
    })

def add_otm(request):
    if request.method=="POST":
        form=OTMForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=OTMForm()
    return render(request, "add_otm.html", {'form': form})

def add_guruh(request):
    if request.method=="POST":
        form=GuruhForm(request.POST)
        if form.is_valid():
            guruh=form.save()
            return redirect('otm', otm_id=guruh.otm.id)
    else:
        form=GuruhForm()
    return render(request, "add_guruh.html", {'form': form})

def add_student(request):
    if request.method=="POST":
        form=StudentForm(request.POST, request.FILES)
        if form.is_valid():
            st=form.save()
            return redirect('guruh', guruh_id=st.guruh.id)
    else:
        form = StudentForm()
    return render(request, "add_student.html", {'form': form})

def update_otm(request, otm_id):
    otm=get_object_or_404(OTM, id=otm_id)
    if request.method=="POST":
        form=OTMForm(request.POST, instance=otm)
        if form.is_valid():
            form.save()
            return redirect('otm', otm_id=otm.id)
    else:
        form = OTMForm(instance=otm)
    return render(request, "add_otm.html", {"form": form})

def delete_otm(request, otm_id):
    otm=get_object_or_404(OTM, id=otm_id)
    otm.delete()
    return redirect('home')

def update_guruh(request, guruh_id):
    guruh=get_object_or_404(Guruh, id=guruh_id)
    if request.method=="POST":
        form=GuruhForm(request.POST, instance=guruh)
        if form.is_valid():
            form.save()
            return redirect('guruh', guruh_id=guruh.id)
    else:
        form=GuruhForm(instance=guruh)
    return render(request, "add_guruh.html", {"form": form})

def delete_guruh(request, guruh_id):
    guruh=get_object_or_404(Guruh, id=guruh_id)
    otm_id=guruh.otm.id
    guruh.delete()
    return redirect('otm', otm_id=otm_id)

def update_student(request, student_id):
    student=get_object_or_404(Student, id=student_id)
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student', student_id=student.id)
    else:
        form=StudentForm(instance=student)
    return render(request, "add_student.html", {"form": form})

def delete_student(request, student_id):
    student=get_object_or_404(Student, id=student_id)
    guruh_id=student.guruh.id
    student.delete()
    return redirect('guruh', guruh_id=guruh_id)
