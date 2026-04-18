from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import QuestionPaper, ImportantQuestion

def index(request):
    papers = QuestionPaper.objects.all()
    important_questions = ImportantQuestion.objects.all()
    return render(request, 'index.html', {'papers': papers, 'important_questions': important_questions})

@login_required
def premium_content(request):
    # Logic to display premium content goes here
    return render(request, 'premium_content.html')

@login_required
def paper_detail(request, paper_id):
    paper = QuestionPaper.objects.get(id=paper_id)
    return render(request, 'paper_detail.html', {'paper': paper})