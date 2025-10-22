from django.http import HttpResponse
from django.shortcuts import render


def index(request):
	return HttpResponse("Привет мир! Это главная страница моего первого Django проекта!")
