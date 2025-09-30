from django.shortcuts import render, HttpResponse
from . import forms

def userInput(req):
    data = {}
    data["form"] = forms.userInput()
    return render(req, "newtemp.html", data)


# Create your views here.
def home(req):
    return HttpResponse("Hello Students!")

def userform(request):
    output = ""
    ans = ""
    try:
        f = request.GET['first']
        l = request.GET['last']
        output = f+l
        ans = "name is: "+output
    except:
        pass
    return render(request, 'forms.html', {"output":ans})

def numform(request):
    output = 0
    ans = ""
    try:
        # if(request.POST['first'] == "")
        f = int (request.POST['first'])
        l = int (request.POST.get('last'))
        output = str(f+l)
        ans = "Total is: "+output
    except:
        pass
    return render(request, 'nums.html', {"output":ans})

def operate(request):
    data = {}
    output = 0
    try:
        # if(request.POST['first'] == "")
        f = int (request.GET['first'])
        l = int (request.GET.get('last'))
        op = request.GET["op"]
        if op =="+" :
            output = f+l
        if op =="-" :
            output = f-l
        if op =="*" :
            output = f*l
        if op =="/" :
            output = f/l

        data = {
            "value1" : f,
            "value2" : l,
            "ans" : output,
        }
    except:
        pass
    return render(request, 'operate.html', {"data":data})
