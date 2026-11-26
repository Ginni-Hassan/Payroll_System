from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import PayrollForm, ContactForm
from .models import Payroll, Contact


def home(request):
    """Homepage."""
    context = {'payroll_count': 0, 'contact_count': 0}
    if request.user.is_authenticated:
        context.update({
            'payroll_count': Payroll.objects.count(),
            'contact_count': Contact.objects.count(),
        })
    return render(request, 'payroll/home.html', context)


@login_required
def payroll_register(request):
    """Register (create) a new payroll entry."""
    if request.method == 'POST':
        form = PayrollForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Payroll registered successfully.')
            return redirect('payroll_list')
    else:
        form = PayrollForm()
    return render(request, 'payroll/register.html', {'form': form})


@login_required
def payroll_list(request):
    """Retrieve all payroll records from the database and display them."""
    query = request.GET.get('q', '').strip()
    payrolls = Payroll.objects.all()
    if query:
        from django.db.models import Q
        payrolls = payrolls.filter(
            Q(payroll_name__icontains=query)
            | Q(dep_name__icontains=query)
            | Q(phone__icontains=query)
        )
    return render(request, 'payroll/payroll_list.html', {'payrolls': payrolls})


@login_required
def contact(request):
    """Contact page: submit to the database, then retrieve and display on the same page."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Contact saved successfully.')
            return redirect('contact')
    else:
        form = ContactForm()

    contacts = Contact.objects.all()
    return render(request, 'payroll/contact.html', {'form': form, 'contacts': contacts})


def signup(request):
    """Simple signup page so a user can create an account to log in with."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, 'Account created successfully.')
            return redirect('home')
    else:
        form = UserCreationForm()

    for field in form.fields.values():
        field.widget.attrs.update({'class': 'form-control'})

    return render(request, 'payroll/signup.html', {'form': form})


def login_view(request):
    """Logging (login) page."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            next_url = request.POST.get('next') or request.GET.get('next')
            if next_url and url_has_allowed_host_and_scheme(
                url=next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'payroll/login.html')


@login_required
def logout_view(request):
    """Logout."""
    auth_logout(request)
    return redirect('home')
