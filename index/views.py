from django.shortcuts import render
from index.models import Client

def index_page(request):
    all_clients = Client.objects.all()
    return render(request, 'index.html', {'clients': all_clients})