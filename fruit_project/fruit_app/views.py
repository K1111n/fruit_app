from django.shortcuts import render

def send_fruits(request):
    fruits = [
        {"name": "Apfel", "weight": 150, "color": "rot", "img": "fruit_app/img/apfel.jpg", "is_ordered": True},
        {"name": "Banane", "weight": 120, "color": "gelb", "img": "fruit_app/img/banane.jpg", "is_ordered": False},
        {"name": "Orange", "weight": 180, "color": "orange", "img": "fruit_app/img/orange.jpg", "is_ordered": True},
        {"name": "Birne", "weight": 140, "color": "grün", "img": "fruit_app/img/birne.jpg", "is_ordered": False},
        {"name": "Kirsche", "weight": 8, "color": "rot", "img": "fruit_app/img/kirsche.jpg", "is_ordered": True}
    ]

    return render(request, 'fruit_app/fruitlist.html', {'fruits': fruits})

def info(request):
    return render(request, 'fruit_app/info.html')