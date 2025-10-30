from django.shortcuts import render
from django.http import HttpResponse
from student.forms import EnquiryForm
from student.models import Enquiry

# Create your views here.
def name(request):
    return HttpResponse("ramanan")
 

def enquiry_form(request):
    if request.method == "POST":
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'thankyou.html')
    else:
        form = EnquiryForm()
    return render(request, 'details.html', {'form': form})

def verify_mobile(request):
    data = None
    if request.method == "POST":
        mobile = request.POST.get('mobile')
        try:
            data = Enquiry.objects.get(mobile=mobile)  
        except Enquiry.DoesNotExist:
            data = None
    return render(request, 'stu.html', {'data': data})
