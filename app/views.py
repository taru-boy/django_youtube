from datetime import date, datetime, timedelta

import pandas as pd
from apiclient.discovery import build
from django.conf import settings
from django.shortcuts import redirect, render
from django.views.generic import View

from .forms import KeywordForm

YOUTUBE_API = build("youtube", "v3", developerKey=settings.YOUTUBE_API_KEY)


class IndexView(View):
    def get(self, request, *args, **kwargs):
        form = KeywordForm(
            request.POST or None,
            initial={
                "items_count": 12,
                "viewcount": 1000,
                "order": "viewcount",
                "search_start": datetime.today() - timedelta(days=30),
                "search_end": datetime.today(),
            },
        )

        return render(request, "app/index.html", {"form": form})
