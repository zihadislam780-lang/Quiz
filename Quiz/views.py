from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .froms import *
# Create your views here.

def registration(request):
    error = ""

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            error = 'Password and Confirm password do not match'

        elif User.objects.filter(username=username).exists():
            error = 'Username is already taken'

        else:
            User.objects.create_user(username=username,email=email,password=password)
            return redirect('login')

    context = {
            'error': error
    }

    return render(request,'register.html',context)


def login_view(request):

    error = ""

    if request.method == "POST":
        username_or_email = request.POST.get("username")
        password = request.POST.get("password")

        username = username_or_email

        if "@" in username_or_email:
            user_obj = User.objects.filter(email=username_or_email).first()
            if user_obj:
                username = user_obj.username

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            error = "Invalid username/email or password"

    context = {
        "error": error,
    }
    return render(request, "login.html", context)


def logout_view(request):
    logout(request)
    return redirect("login")


def participant_info(request):
    if not request.user.is_authenticated:
        return redirect('login')

    participant = Participant.objects.filter(user=request.user).first()

    if request.method == "POST":
        form = ParticipantForm(request.POST,instance=participant)

        if form.is_valid():
            new_participant = form.save(commit=False)
            new_participant.user = request.user
            new_participant.save()
            return redirect('dashboard')
    else:
        form = ParticipantForm(instance=participant)

    context = {
        'form': form
    }
    return render(request,'participant_info.html',context)


def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')

    participant = Participant.objects.filter(user=request.user).first()

    if participant is None:
        return redirect('participant_info')

    quizzes = Quiz.objects.all()
    results = Result.objects.filter(participant=participant)

    context = {
        'participant': participant,
        'quizzes': quizzes,
        'results': results
    }
    return render(request,'dashboard.html',context)


def take_quiz(request, quiz_id):
    if not request.user.is_authenticated:
        return redirect("login")

    participant = Participant.objects.filter(user=request.user).first()
    if participant is None:
        return redirect("participant_info")

    quiz = Quiz.objects.get(id=quiz_id)

    old_result = Result.objects.filter(participant=participant, quiz=quiz).first()
    if old_result is not None:
        return redirect("result", quiz_id=quiz.id)

    if request.method == "POST":
        score = 0
        questions = Question.objects.filter(quiz=quiz)

        for question in questions:
            selected_id = request.POST.get("question_" + str(question.id))
            if selected_id:
                option = Option.objects.get(id=selected_id)
                if option.is_correct:
                    score = score + 1

        Result.objects.create(participant=participant, quiz=quiz, score=score)
        return redirect("result", quiz_id=quiz.id)

    questions = Question.objects.filter(quiz=quiz).order_by("?")
    options = Option.objects.all().order_by("?")

    context = {
        "quiz": quiz,
        "questions": questions,
        "options": options,
    }
    return render(request, "take_quiz.html", context)


def result(request,quiz_id):
    if not request.user.is_authenticated:
        return redirect('login')

    participant = Participant.objects.filter(user=request.user).first()
    if participant is None:
        return redirect('participant_info')

    quiz = Quiz.objects.get(id=quiz_id)
    my_result = Result.objects.filter(participant=participant,quiz=quiz).first()

    if my_result is None:
        return redirect('dashboard')

    position = Result.objects.filter(quiz=quiz,score__gt=my_result.score).count()+1

    all_results = Result.objects.filter(quiz=quiz).order_by('-score')
    total_question = Question.objects.filter(quiz=quiz).count()

    context = {
        'quiz':quiz,
        'my_result':my_result,
        'position':position,
        'all_results':all_results,
        'total_question':total_question,
    }

    return render(request,'result.html',context)