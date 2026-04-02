from django.shortcuts import render

def index_view(request):
    context = {
        'products': [
            {'name': 'Ноутбук', 'price': 50000},
            {'name': 'Мышь', 'price': 1500},
            {'name': 'Клавиатура', 'price': None},
        ]
    }
    return render(request, 'shopapp/index.html', context)

