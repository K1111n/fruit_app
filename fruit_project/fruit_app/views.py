from django.shortcuts import render

def send_fruits(request):
    fruits = [
        {"name": "Apfel", "weight": 150, "color": "rot"},
        {"name": "Banane", "weight": 120, "color": "gelb"},
        {"name": "Orange", "weight": 180, "color": "orange"},
        {"name": "Traube", "weight": 5, "color": "grün"},
        {"name": "Erdbeere", "weight": 12, "color": "rot"}
    ]

    return render(request, 'fruit_app/fruitlist.html', {'fruits': fruits})