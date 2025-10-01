from django.http import Http404
from django.shortcuts import render
from rest_framework import viewsets, status, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from cofe.models import MenuItem, Category
from cofe.serializers import MenuItemSerializer, MenuItemListSerializer, CategorySerializer
from django.http import JsonResponse
from django.urls import get_resolver



# Create your views here.
class MenuItemCreateAPIView(APIView):

    def post(self, request, *args, **kwargs):
        serializer = MenuItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)


class MenuItemListAPIView(APIView):

    def get(self, request, *args, **kwargs):
        queryset = MenuItem.objects.all()
        serializer = MenuItemListSerializer(queryset, many=True)
        return Response(serializer.data)

    def all_urls(request):
        url_patterns = get_resolver().url_patterns
        urls = [str(pattern.pattern) for pattern in url_patterns]
        return JsonResponse(urls, safe=False)




class MenuItemDetailAPIView(APIView):

    def get_object(self):
        pk=self.kwargs['pk']
        try:
            return MenuItem.objects.get(pk=pk)
        except MenuItem.DoesNotExist:
            raise Http404


    def get(self, request, *args, **kwargs):
        pk = self.kwargs.get('pk')
        queryset = self.get_object()
        serializer = MenuItemListSerializer(queryset)#many=True)
        return Response(serializer.data)

class  MenuItemUpdateAPIView(APIView):
    def get_object(self):
        pk=self.kwargs['pk']
        try:
            return MenuItem.objects.get(pk=pk)
        except MenuItem.DoesNotExist :
            raise Http404

    def put(self, request, *args, **kwargs):
        instance =self.get_object()
        serializer = MenuItemSerializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MenuItemDeleteAPIView(APIView):
    def get (self, request, *args, **kwargs):
        queryset = self.get_object()
        serializer = MenuItemSerializer(queryset)
        return Response(serializer.data)

    def get_object(self):
        pk=self.kwargs['pk']
        try:
            return MenuItem.objects.get(pk=pk)
        except MenuItem.DoesNotExist :
            raise Http404

    def delete(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class MenuItemListCreateAPIView(APIView):
    def get(self, request, *args, **kwargs):
        queryset = MenuItem.objects.all()
        serializer = MenuItemListSerializer(queryset, many=True)
        return Response(serializer.data)
    def post(self, request, *args, **kwargs):
        serializer = MenuItemListSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MenuDetailUpdateDestroyAPIView(APIView):


    def get_object(self):
        pk=self.kwargs['pk']
        try:
            return MenuItem.objects.get(pk=pk)
        except MenuItem.DoesNotExist :
            raise Http404


    def get(self, request, *args, **kwargs):
        pk = self.kwargs.get('pk')
        queryset = self.get_object()
        serializer = MenuItemListSerializer(queryset)#many=True)
        return Response(serializer.data)

    def delete(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    def put(self, request, *args, **kwargs):
        instance =self.get_object()
        serializer = MenuItemSerializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CategoryCreateAPIView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class CategoryDetailUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class MenuItemModelViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer






