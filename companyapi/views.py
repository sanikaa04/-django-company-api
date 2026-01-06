from django.http import HttpResponse

def home_page(request):  #this is first step to create a view then go to urls.py to link it
    print("home page requested")
    return HttpResponse("Welcome to the Company API Home Page")