from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_POST
# Create your views here.
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User, Group
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Q
from main import models
from main.models import Inquiry, Project
from .forms import InquiryForm, ProjectForm
from main.models import Inquiry, Project, Task, Testimonial
from .forms import InquiryForm, ProjectForm, TaskForm
from django.utils import timezone
from django.http import HttpResponse


def home(request):

    if request.method == 'POST':

        form = InquiryForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Your inquiry has been submitted successfully!"
            )

            return redirect('home')

    else:
        form = InquiryForm()

    testimonials = Testimonial.objects.filter(
        is_active=True
    ).order_by('-created_at')

    return render(
        request,
        'index.html',
        {
            'form': form,
            'testimonials': testimonials,
        }
    )

    


@staff_member_required
def dashboard(request):

    context = {
        'total_users': User.objects.count(),
        'total_groups': Group.objects.count(),
        'total_inquiries': Inquiry.objects.count(),
        'recent_inquiries': Inquiry.objects.all().order_by('-id')[:5],
        'recent_projects': Project.objects.all().order_by('-id')[:5],
        'on_hold_projects': Project.objects.filter(status='On Hold').count(),


'total_tasks': Task.objects.count(),

'pending_tasks': Task.objects.filter(status='Pending').count(),

'in_progress_tasks': Task.objects.filter(status='In Progress').count(),

'completed_tasks': Task.objects.filter(status='Completed').count(),

'overdue_tasks': Task.objects.filter(
    due_date__lt=timezone.localdate()
).exclude(
    status='Completed'
).count(),

'upcoming_tasks': Task.objects.filter(
    due_date__gte=timezone.localdate(),
    due_date__lte=timezone.localdate() + timezone.timedelta(days=7)
).exclude(
    status='Completed'
).count(),


'project_chart_data': [
    Project.objects.filter(status='Pending').count(),
    Project.objects.filter(status='Ongoing').count(),
    Project.objects.filter(status='Completed').count(),
    Project.objects.filter(status='On Hold').count(),
],

        # Project Summary
        'total_projects': Project.objects.count(),
        'ongoing_projects': Project.objects.filter(status='Ongoing').count(),
        'completed_projects': Project.objects.filter(status='Completed').count(),
        'pending_projects': Project.objects.filter(status='Pending').count(),
    }

    

    return render(request, 'main/dashboard.html', context)


@staff_member_required
def add_inquiry(request):

    if request.method == 'POST':

        form = InquiryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:
        form = InquiryForm()

    return render(
        request,
        'main/inquiry_form.html',
        {'form': form}
    )

@staff_member_required
def view_inquiry(request, id):
    inquiry = get_object_or_404(Inquiry, id=id)

    return render(request, 'main/view_inquiry.html', {
        'inquiry': inquiry
    })


@staff_member_required
def edit_inquiry(request, id):
    inquiry = get_object_or_404(Inquiry, id=id)

    if request.method == 'POST':
        form = InquiryForm(request.POST, instance=inquiry)

        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = InquiryForm(instance=inquiry)

    return render(request, 'main/edit_inquiry.html', {
        'form': form,
        'inquiry': inquiry
    })


@staff_member_required
@require_POST
def delete_inquiry(request, id):
    inquiry = get_object_or_404(Inquiry, id=id)
    inquiry.delete()

    return redirect('dashboard')



@staff_member_required
def add_project(request):

    if request.method == 'POST':
        form = ProjectForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('project_list')

    else:
        form = ProjectForm()

    return render(request, 'main/add_project.html', {
        'form': form
    })



@staff_member_required
def project_list(request):
    projects = Project.objects.all().order_by('-id')

    search = request.GET.get('search', '')
    status = request.GET.get('status', '')

    if search:
        projects = projects.filter(
            Q(project_name__icontains=search) |
            Q(client_name__icontains=search) |
            Q(location__icontains=search)
        )

    if status:
        projects = projects.filter(status=status)

    return render(request, 'main/project_list.html', {
        'projects': projects,
        'search': search,
        'selected_status': status,
    })




@staff_member_required
def view_project(request, id):
    project = get_object_or_404(Project, id=id)

    return render(request, 'main/view_project.html', {
        'project': project
    })


@staff_member_required
def edit_project(request, id):
    project = get_object_or_404(Project, id=id)

    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)

        if form.is_valid():
            form.save()
            return redirect('project_list')

    else:
        form = ProjectForm(instance=project)

    return render(request, 'main/edit_project.html', {
        'form': form,
        'project': project
    })

@staff_member_required
@require_POST
def delete_project(request, id):
    project = get_object_or_404(Project, id=id)
    project.delete()

    return redirect('project_list')



@staff_member_required
def add_task(request):

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = TaskForm()

    return render(request, 'main/add_task.html', {
        'form': form
    })


@staff_member_required
def task_list(request):
    tasks = Task.objects.all().order_by('-id')

    return render(request, 'main/task_list.html', {
        'tasks': tasks
    })


@staff_member_required
def edit_task(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)

    return render(request, 'main/edit_task.html', {
        'form': form,
        'task': task
    })


@staff_member_required
@require_POST
def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect('task_list')


@staff_member_required
def view_task(request, id):
    task = get_object_or_404(Task, id=id)

    return render(request, 'main/view_task.html', {
        'task': task
    })


@staff_member_required
def task_list(request):
    tasks = Task.objects.select_related('project').all().order_by('-id')

    search = request.GET.get('search', '')
    status = request.GET.get('status', '')
    project_id = request.GET.get('project', '')

    if search:
        tasks = tasks.filter(
            Q(task_name__icontains=search) |
            Q(assigned_to__icontains=search)
        )

    if status:
        tasks = tasks.filter(status=status)

    if project_id:
        tasks = tasks.filter(project_id=project_id)

    return render(request, 'main/task_list.html', {
        'tasks': tasks,
        'search': search,
        'selected_status': status,
        'selected_project': project_id,
        'projects': Project.objects.all(),
    })


def robots_txt(request):
    content = """User-agent: *
Allow: /

Disallow: /admin/
Disallow: /dashboard/

Sitemap: https://banshee-website.onrender.com/sitemap.xml
"""
    response = HttpResponse(content, content_type="text/plain")
    response["Cache-Control"] = "no-cache, no-store, must-revalidate"
    return response

