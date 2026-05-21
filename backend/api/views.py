from rest_framework.views import APIView
from rest_framework.response import Response

from openai import OpenAI

from .models import ChatHistory


# DeepSeek客户端
client = OpenAI(
    api_key="sk-89ff5348bd68431ab629e51abf01c03b",
    base_url="https://api.deepseek.com"
)


class ChatView(APIView):

    def post(self, request):

        try:

            # 获取前端问题
            message = request.data.get("message")

            # 调用DeepSeek
            response = client.chat.completions.create(

                model="deepseek-chat",

                messages=[
                    {
                        "role": "system",
                        "content": "你是一名专业医疗AI助手"
                    },
                    {
                        "role": "user",
                        "content": str(message)
                    }
                ]

            )

            # AI回复
            answer = response.choices[0].message.content

            # 保存数据库
            ChatHistory.objects.create(
                question=message,
                answer=answer
            )

            # 返回前端
            return Response({
                "code": 200,
                "answer": answer
            })

        except Exception as e:

            return Response({
                "code": 500,
                "msg": f"AI服务异常：{str(e)}"
            })


class HistoryView(APIView):

    def get(self, request):

        data = ChatHistory.objects.all().order_by("-id")

        result = []

        for item in data:

            result.append({
                "question": item.question,
                "answer": item.answer,
                "time": item.created_at.strftime("%Y-%m-%d %H:%M")
            })

        return Response({
            "code": 200,
            "data": result
        })

