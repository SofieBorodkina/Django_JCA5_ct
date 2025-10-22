from django.shortcuts import render, get_object_or_404
from .models import Quote


def quote_list(request):
    quotes = Quote.objects.all().order_by('-created_at')
    return render(request, 'quotes/quote_list.html', {"quotes": quotes})

def quote_detail(request, pk):
    quote = get_object_or_404(Quote, pk=pk)
    return render(request, 'quotes/quote_detail.html', {"quote": quote})


