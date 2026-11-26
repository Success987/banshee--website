from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import InquiryForm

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

    return render(
        request,
        'index.html',
        {'form': form}
    )
