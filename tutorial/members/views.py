from django.template import loader
from django.http import HttpResponse

from .serializers import MemberSerializer
from .models import Member
from django.db.models import Q
from rest_framework.viewsets import ModelViewSet

def members(request):
    mymembers = Member.objects.all().values()
    template = loader.get_template('all_members.html')
    context ={
        'mymembers': mymembers,
    }
    return HttpResponse(template.render(context, request))

def details(request,id):
    mymember = Member.objects.get(id=id)
    template = loader.get_template('details.html')
    context={
        'mymember':mymember,
    }
    return HttpResponse(template.render(context,request))

def main(request):
    template =loader.get_template('main.html')
    return HttpResponse(template.render())

def testing(request):
  mydata = ['apple', 'banana', 'cherry']
  template = loader.get_template('template.html')
  context = {
    'fruits': mydata,
  }
  return HttpResponse(template.render(context, request))



class MembersViewSet(ModelViewSet):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer
