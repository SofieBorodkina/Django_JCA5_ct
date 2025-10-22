from django.shortcuts import render
from django.http import HttpRequest,HttpResponse

def main(request):
    jmeno = "Kareel"
    jo = [1,2,3,4,7,8]

    return render(request,'index.html',{
        'jmeno':jmeno,
        'seznam':jo,
    })

def neco(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Neco jeneho")