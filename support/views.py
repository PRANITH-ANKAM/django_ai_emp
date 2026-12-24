from django.shortcuts import render, get_object_or_404
import json
from django.http import JsonResponse
from .agents import run_support_agent
from orders.models import Order
from .models import Conversation, Message
# Create your views here.

def chat(request, order_id):
    if request.method != 'POST':
        return JsonResponse({"error": "POST required"}, status=405)

    data = json.loads(request.body)
    user_message = data.get("message", "").strip()

    if not user_message:
        return JsonResponse({"error": "Empty message"}, status=400)

    order = get_object_or_404(Order, id=order_id, user=request.user)


    conversation, created = Conversation.objects.get_or_create(user=request.user, order=order)

    Message.objects.create(conversation=conversation, role="user", content=user_message)

    # SEnd your message and conversation to LLM
    reply = run_support_agent(user_message, conversation.id, order_id, request.user.id)

    #Store the LLM reply

    Message.objects.create(conversation=conversation, role="assistant", content=reply)
    

    return JsonResponse({"reply": reply})
