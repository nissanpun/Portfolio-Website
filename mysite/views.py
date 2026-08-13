from django.http import HttpResponse
from django.shortcuts import render
from mysite.models import MyDetails, Qualification, Experience, Certification





def home(request):
    my_details = MyDetails.objects.first()  # Get the first instance of MyDetails
    qualifications = Qualification.objects.all()  # Get all instances of Qualification
    experiences = Experience.objects.all()  # Get all instances of Experience
    certifications = Certification.objects.all()  # Get all instances of Certification
    context = {
        'details': my_details,
        'qualifications': qualifications,
        'experiences': experiences,
        'certifications': certifications  
    }
    """
    print(my_details)  
    print(my_details.first_name)
    print(my_details.last_name)
    print(my_details.profile_image)
    """
    return render(request, 'mysite/home.html', context)

def about(request):
    return render(request, 'mysite/about.html')

def CV(request):
    return render(request, 'mysite/CV.html')

def projects(request):
    return render(request, 'mysite/projects.html')




# Create your views here.
