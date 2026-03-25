from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render
from django.http import StreamingHttpResponse
from .models import Query
from .agent import run_agent


def home_page(request):
    return render(request, 'index.html')


def stream_response(answer):
    for char in answer:
        yield char


@api_view(['POST'])
def ask_query(request):
    question = request.data.get("question")

    if not question:
        return Response({"error": "Question required"}, status=400)

    answer = run_agent(question)

    Query.objects.create(question=question, answer=answer)

    return StreamingHttpResponse(stream_response(answer), content_type='text/plain')


@api_view(['GET'])
def get_history(request):
    data = Query.objects.all().order_by('-created_at')[:10]
    return Response(list(data.values()))