from django.shortcuts import render


def index(request):
    shots = [
        {"img": "https://i.pinimg.com/736x/19/8b/47/198b47c8ddda777681395aa4780f679d.jpg", "designer": "Mojunify", "likes": 420},
        {"img": "https://i.pinimg.com/736x/2c/9a/cf/2c9acf4a21050013555ab4151a39a92b.jpg", "designer": "yarden", "likes": 342},
        {"img": "https://i.pinimg.com/736x/0a/57/eb/0a57eba123924c8023edad8982098789.jpg", "designer": "olawale oluwatosin", "likes": 310},
        {"img": "https://i.pinimg.com/736x/1a/f7/a0/1af7a0fcbaa5b96c2b3178c51166b280.jpg", "designer": "Chaimaatamani", "likes": 454},
    ]
    return render(request, "index.html", {"shots": shots})
