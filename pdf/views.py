from django.shortcuts import render, redirect
from .models import Profile
import pdfkit
from django.http import HttpResponse
from django.template import loader
from pdfkit.configuration import Configuration as Config


# Create your views here.
def accept(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone_no = request.POST.get('phone_no', '')
        summary = request.POST.get('summary', '')
        relationships = request.POST.get('relationships', '')
        chosen_salary = request.POST.get('chosen_salary', '')
        rank = request.POST.get('rank', '')
        degree = request.POST.get('degree', '')
        school = request.POST.get('school', '')
        university = request.POST.get('university', '')
        previous_work = request.POST.get('previous_work', '')
        skills = request.POST.get('skills', '')

        # Create a new Profile object and save it to the database
        profile = Profile(
            name=name, email=email, phone_no=phone_no, summary=summary,
            relationships=relationships, chosen_salary=chosen_salary, rank=rank,
            degree=degree, school=school, university=university, previous_work=previous_work,
            skills=skills
        )
        profile.save()

        # Redirect to the cv page to view the newly created profile
        return redirect('cv', id=profile.id)

    return render(request, 'pdf/accept.html')


def cv(request, id):
    user_profile = Profile.objects.get(pk=id)
    template = loader.get_template('pdf/cv.html')
    html = template.render({'user_profile': user_profile})

    # Specify the path to wkhtmltopdf executable
    path_wkhtmltopdf = r'C:\wkhtmltopdf\bin\wkhtmltopdf.exe'
    # Create a config object with the path to wkhtmltopdf
    config = Config(wkhtmltopdf=path_wkhtmltopdf)

    # Generate pdf using pdfkit with the specified config
    options = {
        'page-size': 'Letter',
        'encoding': "UTF-8",
    }
    pdf = pdfkit.from_string(html, False, options, configuration=config)

    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="cv.pdf"'
    return response

def list(request):
    profiles = Profile.objects.all()
    return render(request, 'pdf/list.html', {'profiles': profiles})