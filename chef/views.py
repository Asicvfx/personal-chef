from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .agent import run_chef_agent

@csrf_exempt
def chat(request):
    if request.method == "POST":
        data = json.loads(request.body)

        message = data.get("message")
        thread_id = data.get("thread_id", "default")

        response = run_chef_agent(message, thread_id)

        return JsonResponse({"response": response})

    return JsonResponse({"error": "Only POST method allowed"})
