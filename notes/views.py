from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import Note
#from django.db import connection

@login_required
def home(request):
    search = request.GET.get('q', '')
    #fixed version of flaw 1 - A01
    notes = Note.objects.filter(owner=request.user)
    #flaw 1 - A01
    #notes = Note.objects.all()

    # flaw 2 - A03  SQL Injection
    #if search:
        #with connection.cursor() as cursor:
            #print("SQL query:", "SELECT * FROM notes_note WHERE owner_id = %s AND title LIKE '%%" + search + "%%'")
            #cursor.execute(
                #"SELECT * FROM notes_note WHERE owner_id = %s AND title LIKE '%%" + search + "%%'",
                #[request.user.id]
            #)
            #rows = cursor.fetchall()

        #note_ids = [row[0] for row in rows]
        #notes = Note.objects.filter(id__in=note_ids, owner=request.user)
    #fixed version of flaw 2 - A03
    if search:
        notes = notes.filter(title__icontains=search)

    return render(request, 'notes/home.html', {'notes':notes})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        
    else:
        form = UserCreationForm()
    
    return render(request, 'notes/register.html', {'form': form})

def loginView(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
    else:
        form = AuthenticationForm()
    
    return render(request, 'notes/login.html', {'form': form})

def logoutView(request):
    if request.method == "POST":
        logout(request)
    
    return redirect('login')

@login_required
def addNote(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')

        Note.objects.create(
            owner = request.user,
            title = title,
            content = content
        )
    return redirect('home')

@login_required
def deleteNote(request, note_id):
    if request.method == "POST":
        note = Note.objects.get(id=note_id, owner=request.user)
        note.delete()

    return redirect('home')

#def debug_test(request):
#    raise Exception("A05 debug demonstration")