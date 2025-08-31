# from django.shortcuts import render, redirect
# from .forms import RegisterForm
# from django.contrib import messages
# from django.contrib.auth import authenticate, login

# # --- User Login View ---
# def user_login(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)

#         if user:
#             login(request, user)
#             return redirect('main')
#         else:
#             messages.error(request, "Invalid credentials")


#     return render(request, 'login.html')


# # --- User Registration View ---
# def user_register(request):
#     if request.method == 'POST':

#         form = RegisterForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Account created successfully! Please log in.")
#             return redirect('login')
#     else:
#         form = RegisterForm()
#     return render(request, 'register.html', {'form': form})


# # --- Main Dashboard View ---
# def dashboard(request):
#     return redirect('main')

# def main_page(request):
#     return render(request, 'main.html')
# def profile(request):
#     return render(request,'profile.html')

# # --- Additional Functional Views ---
# def notes(request):
#     return render(request, 'notes.html')

# def homework(request):
#     return render(request, 'homework.html')

# def youtube(request):
#     return render(request, 'youtube.html')

# def todo(request):
#     return render(request, 'todo.html')

# def books(request):
#     return render(request, 'books.html')

# def dictionary(request):
#     return render(request, 'dictionary.html')

# def wikipedia(request):
#     return render(request, 'wikipedia.html')

# def conversion(request):
#     return render(request, 'conversion.html')


# # --- ✅ Profile View ---
# def profile_view(request):
#     student_info = {
#         'name': 'Sabikun Nahar Nova',
#         'id': '0822220205101028',
#         'department': 'Computer Science & Engineering',
#         'year': '3rd Year',
#         'email': 'nova@example.com',
#         'photo': 'images/picture2.png',
#     }

#     todos = [
#         {'id': 1, 'title': 'Finish OS Lab', 'completed': True},
#     ]

#     homeworks = [
#         {'id': 1, 'subject': 'Networking', 'title': 'Lab Report',
#          'description': 'Subnetting using routers', 'due': '20 June 2025', 'completed': True},
#     ]

#     return render(request, 'profile.html', {
#         'student': student_info,
#         'todos': todos,
#         'homeworks': homeworks
#     })
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import ObjectDoesNotExist
from .forms import RegisterForm, ReviewForm
from .models import StudentPortal, Todo, Homework, Review

# --- Root View (Always shows login) ---
def root_view(request):
    return render(request, 'login.html')

# --- User Login View ---
def user_login(request):
    if request.user.is_authenticated:
        return redirect('main')
        
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('main')
        else:
            messages.error(request, "ব্যবহারকারীর নাম বা পাসওয়ার্ড ভুল")
    return render(request, 'login.html')

# --- User Registration View ---
def user_register(request):
    if request.user.is_authenticated:
        return redirect('main')
        
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "অ্যাকাউন্ট সফলভাবে তৈরি হয়েছে! অনুগ্রহ করে লগইন করুন।")
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

# --- Main Dashboard View ---
@login_required
def main_page(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.save()
            messages.success(request, "Thank you for your review!")
            return redirect('main')
    else:
        form = ReviewForm()
    
    context = {
        'review_form': form,
    }
    return render(request, 'main.html', context)

# --- Profile View (Improved) ---
@login_required
def profile_view(request):
    try:
        user = request.user
        student_portal = StudentPortal.objects.filter(user=user).first()

        # Get all todos and homework for the user
        all_todos = Todo.objects.filter(user=user)
        all_homework = Homework.objects.filter(user=user)

        # Perform calculations on the full querysets
        completed_todos = all_todos.filter(is_finished=True).count()
        total_todos = all_todos.count()
        todo_progress = round((completed_todos / total_todos * 100), 2) if total_todos > 0 else 0

        completed_homework = all_homework.filter(is_finished=True).count()
        total_homework = all_homework.count()
        homework_progress = round((completed_homework / total_homework * 100), 2) if total_homework > 0 else 0

        # Now, get the latest 5 for display
        latest_todos = all_todos.order_by('-created_at')[:5]
        latest_homework = all_homework.order_by('-due_date')[:5]

        context = {
            'user': user,
            'student_portal': student_portal,
            'todos': latest_todos,  # Pass the sliced queryset to the template
            'homework': latest_homework, # Pass the sliced queryset to the template
            'todo_progress': todo_progress,
            'homework_progress': homework_progress,
        }
        return render(request, 'profile.html', context)

    except Exception as e:
        messages.error(request, f"An error occurred while loading the profile: {str(e)}")
        return redirect('main')

# --- Notes View ---
@login_required
def notes(request):
    return render(request, 'notes.html')

# --- Homework View (Improved) ---
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Homework

@login_required
def homework(request):
    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'create':
            subject = request.POST.get('subject')
            title = request.POST.get('title')
            description = request.POST.get('description')
            due_date = request.POST.get('due')
            is_finished = request.POST.get('is_finished') == 'on'

            try:
                Homework.objects.create(
                    user=request.user,
                    subject=subject,
                    title=title,
                    description=description,
                    due_date=due_date,
                    is_finished=is_finished
                )
                messages.success(request, "হোমওয়ার্ক সফলভাবে যুক্ত হয়েছে।")
            except Exception as e:
                messages.error(request, f"সমস্যা হয়েছে: {str(e)}")

        elif action == 'complete':
            homework_id = request.POST.get('homework_id')
            try:
                hw = Homework.objects.get(id=homework_id, user=request.user)
                hw.is_finished = True
                hw.save()
                messages.success(request, "হোমওয়ার্ক কমপ্লিটেড হিসেবে মার্ক করা হয়েছে।")
            except Homework.DoesNotExist:
                messages.error(request, "হোমওয়ার্ক খুঁজে পাওয়া যায়নি।")

        elif action == 'delete':
            homework_id = request.POST.get('homework_id')
            try:
                hw = Homework.objects.get(id=homework_id, user=request.user)
                hw.delete()
                messages.success(request, "হোমওয়ার্ক সফলভাবে ডিলিট হয়েছে।")
            except Homework.DoesNotExist:
                messages.error(request, "হোমওয়ার্ক খুঁজে পাওয়া যায়নি।")

        return redirect('homework')

    # GET: Show homework list
    homeworks = Homework.objects.filter(user=request.user).order_by('-due_date')
    homeworks_completed = all(hw.is_finished for hw in homeworks) if homeworks else False

    return render(request, 'homework.html', {
        'homeworks': homeworks,
        'homeworks_completed': homeworks_completed
    })

# --- YouTube View ---
@login_required
def youtube(request):
    return render(request, 'youtube.html')

# --- To-Do View (Improved) ---
@login_required
def todo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            Todo.objects.create(user=request.user, title=title)
            return redirect('todo')
    try:
        todos = Todo.objects.filter(user=request.user).order_by('-id')
        return render(request, 'todo.html', {'todos': todos})
    except Exception as e:
        messages.error(request, f"An error occurred: {str(e)}")
        return redirect('main')

# --- Books View ---
@login_required
def books(request):
    return render(request, 'books.html')

# --- Dictionary View ---
@login_required
def dictionary(request):
    return render(request, 'dictionary.html')

# --- Wikipedia View ---
@login_required
def wikipedia(request):
    return render(request, 'wikipedia.html')

# --- Conversion Tool View ---
@login_required
def conversion(request):
    return render(request, 'conversion.html')

@login_required
def complete_todo(request, todo_id):
    try:
        todo = Todo.objects.get(id=todo_id, user=request.user)
        todo.is_finished = True
        todo.save()
    except Todo.DoesNotExist:
        messages.error(request, "To-do item not found.")
    return redirect('todo')

@login_required
def delete_todo(request, todo_id):
    try:
        todo = Todo.objects.get(id=todo_id, user=request.user)
        todo.delete()
    except Todo.DoesNotExist:
        messages.error(request, "To-do item not found.")
    return redirect('todo')

# --- Student List View (Improved) ---
@login_required
def student_list(request):
    try:
        if not request.user.is_superuser:
            messages.warning(request, "আপনার এই পৃষ্ঠা দেখার অনুমতি নেই")
            return redirect('main')
            
        students = StudentPortal.objects.all().order_by('user__username')
        return render(request, 'students.html', {'students': students})
    except Exception as e:
        messages.error(request, f"ছাত্র তালিকা লোড করতে সমস্যা হয়েছে: {str(e)}")
        return redirect('main')

# --- All Reviews View ---
@login_required
def all_reviews(request):
    # Get all reviews with pagination
    from django.core.paginator import Paginator
    
    reviews_list = Review.objects.all()
    paginator = Paginator(reviews_list, 12)  # Show 12 reviews per page for better grid layout
    
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Calculate average rating
    total_reviews = reviews_list.count()
    if total_reviews > 0:
        average_rating = sum(review.rating for review in reviews_list) / total_reviews
        average_rating = round(average_rating, 1)
    else:
        average_rating = 0
    
    # Get rating distribution
    rating_distribution = {}
    for i in range(1, 6):
        rating_distribution[i] = reviews_list.filter(rating=i).count()
    
    context = {
        'page_obj': page_obj,
        'total_reviews': total_reviews,
        'average_rating': average_rating,
        'rating_distribution': rating_distribution,
    }
    return render(request, 'all_reviews.html', context)
    
    
from django.contrib.auth import logout
from django.shortcuts import redirect

def user_logout(request):
    logout(request)
    return redirect('login')  # or 'main' if you want to go to the homepage
