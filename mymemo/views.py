from django.shortcuts import render
from django.http import HttpResponse
from .models import *
# Create your views here.
def index(request):
    lists = Memo.objects.all()
    data = {'lists' : lists} #장고는 딕셔너리타입으로 각 변수(모델) 담음
    return render(request, 'main.html', data) 

def create(request):
    content = request.POST['memoContent']
    usermemo = Memo(text=content)
    usermemo.save()
    return HttpResponse("메모작성 요청 내용 = "+content)
    
