from decimal import Decimal

from django.db.models.aggregates import Avg
from django.db.models.functions import Coalesce
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from owners.models import Owner
from reviews.models import Review
from tools.models import HandTool


def dashboard(request: HttpRequest) -> HttpResponse:
    rated_tools = HandTool.objects.annotate(avg_rating=Coalesce(Avg('reviews__rating'), Decimal(0.0))).order_by('-avg_rating')[:10]

    tools_count = HandTool.objects.count()
    owners_count = Owner.objects.count()
    reviews_count = Review.objects.count()

    context = {
        'top_tools': rated_tools,
        'tools_count': tools_count,
        'owners_count': owners_count,
        'reviews_count': reviews_count
    }

    return render(request, 'tools/dashboard.html', context)
