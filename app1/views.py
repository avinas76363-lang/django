from django.shortcuts import render

# Create your views here.
def n(request):
    return render(request,'test.html')