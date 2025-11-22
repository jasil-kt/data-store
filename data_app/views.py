from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Data
from .serializers import DataSerializer

def store_page(request):
    return render(request, 'store.html')

def fetch_page(request):
    return render(request, 'fetch.html')

@api_view(['POST'])
def store_data(request):
    serializer = DataSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Data stored successfully", "data": serializer.data})
    return Response(serializer.errors)


@api_view(['GET'])
def fetch_data(request):
    items = Data.objects.all()
    serializer = DataSerializer(items, many=True)
    return Response(serializer.data)
