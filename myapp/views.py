from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import RegisterForm,LoginForm
from django.contrib.auth import login, logout
from .models import *
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'basic/index.html')

def about(request):
    return render(request, 'basic/about.html')


def team(request):
    return render(request, 'basic/team.html')


def events(request):
    return render(request, 'basic/events.html')

def contact(request):
    return render(request, 'basic/contact.html')

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! You can now login.")
            return redirect('login')
        else:
            # Debug: print errors to console
            print(form.errors)
            messages.error(request, "Registration failed. Please correct the errors below.")
    else:
        form = RegisterForm()
    
    return render(request, 'basic/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            # 🔹 Role based redirect
            if user.user_type == 'admin':
                return redirect('home')  # Admin dashboard URL
            elif user.user_type == 'instructor':
                return redirect('instructor_dashboard')  # Instructor dashboard URL
            elif user.user_type == 'customer':
                return redirect('home')  # Customer landing page
            else:
                return redirect('home')
        else:
            messages.error(request, "Invalid username or password")
    else:
        form = LoginForm()

    return render(request, 'basic/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect('login')  # redirect to login page after logout

def departments(request):
    departments = Department.objects.all()
    return render(request, 'basic/departments.html', {'departments': departments})

def course(request):
    departments = Department.objects.all()
    courses = Course.objects.all()

    dept_id = request.GET.get('department')
    active_dept = int(dept_id) if dept_id else None

    if active_dept:
        courses = courses.filter(department_id=active_dept)

    return render(request, 'basic/course.html', {
        'departments': departments,
        'courses': courses,
        'active_dept': active_dept
    })


@login_required
def book_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    # Prevent duplicate booking
    if Order.objects.filter(user=request.user, course=course).exists():
        messages.warning(request, "You have already booked this course!")
        return redirect('my_orders')

    payment_choices = Order.get_payment_choices()  # dynamic

    if request.method == "POST":
        Order.objects.create(
            user=request.user,
            course=course,
            full_name=request.POST.get('full_name'),
            address=request.POST.get('address'),
            state=request.POST.get('state'),
            pin_code=request.POST.get('pin_code'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            notes=request.POST.get('notes'),
            payment_method=request.POST.get('payment'),
            total_price=course.price
        )
        messages.success(request, "Course booked successfully!")
        return redirect('my_orders')

    return render(request, 'basic/checkout.html', {
        'course': course,
        'payment_choices': payment_choices
    })


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).select_related('course', 'course__department')
    
    # Fetch courses for which user has already taken the exam
    user_exams = UserExam.objects.filter(user=request.user).values_list('course_id', flat=True)
    
    context = {
        'orders': orders,
        'user_exams': list(user_exams),  # convert to list for template "in" check
    }
    return render(request, 'basic/my_orders.html', context)


@login_required
def take_exam(request, course_id):
    print("##########", course_id)
    course = get_object_or_404(Course, id=course_id)
    questions = Question.objects.filter(course=course).prefetch_related('options')

    # ✅ Prevent multiple attempts
    if UserExam.objects.filter(user=request.user, course=course).exists():
        messages.warning(request, "You already attempted this exam")
        return redirect('my_orders')

    total = questions.count()

    if total == 0:
        messages.error(request, "No questions available for this exam")
        return redirect('my_orders')

    if request.method == "POST":
        score = 0

        user_exam = UserExam.objects.create(
            user=request.user,
            course=course,
            score=0
        )

        for question in questions:
            selected_option_id = request.POST.get(str(question.id))

            if selected_option_id:
                option = Option.objects.get(id=selected_option_id)

                UserAnswer.objects.create(
                    user_exam=user_exam,
                    question=question,
                    selected_option=option
                )

                if option.is_correct:
                    score += 1

        percentage = (score / total) * 100
        user_exam.score = percentage
        user_exam.save()

        messages.success(request, f"Exam submitted! Your score: {score}/{total}")
        return redirect('my_orders')

    return render(request, 'basic/exam.html', {
        'course': course,
        'questions': questions
    })


@login_required
def exam_result(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    user_exam = UserExam.objects.filter(
        user=request.user,
        course=course
    ).order_by('-attempted_at').first()

    if not user_exam:
        messages.error(request, "No exam attempt found")
        return redirect('my_orders')

    questions = Question.objects.filter(course=course).prefetch_related('options')

    results = []
    for q in questions:
        user_answer = user_exam.answers.filter(question=q).first()

        results.append({
            'question': q,
            'options': q.options.all(),
            'selected_option': user_answer.selected_option if user_answer else None,
        })

    return render(request, 'basic/exam_result.html', {
        'course': course,
        'user_exam': user_exam,
        'results': results,
    })

