from django.shortcuts import render

# Create your views here.




def filter(request):
    import datetime
    time=datetime.datetime.now()
    d = {'data':'HI THIS IS FILTER CONcept','time':time,'c':1}
    return render(request,'filter.html',d)
   
