from django.shortcuts import render

# careers/views.py
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_protect
from .forms import ApplicationForm

@require_POST
@csrf_protect
def apply(request):
    """Accepts multipart/form-data from the popup (with CV). Returns JSON."""
    form = ApplicationForm(request.POST, request.FILES)
    if form.is_valid():
        form.save()
        return JsonResponse({"ok": True})
    # Return field errors in a simple way your JS can display
    return JsonResponse({"ok": False, "errors": form.errors}, status=400)

