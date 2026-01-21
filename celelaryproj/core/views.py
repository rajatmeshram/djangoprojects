from django.shortcuts import render
from core.task import add
def index(request):
    result = add.delay(4, 6)
    return render(request, 'core/index.html', {'task_id': result.id})
