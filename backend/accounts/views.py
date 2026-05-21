from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.http import JsonResponse
import json


# =========================
# 注册接口
# =========================
@csrf_exempt
def register(request):
    if request.method == "POST":
        data = json.loads(request.body)

        username = data.get("username")
        password = data.get("password")

        if not username or not password:
            return JsonResponse({"code": 1, "message": "参数不能为空"})

        if User.objects.filter(username=username).exists():
            return JsonResponse({"code": 1, "message": "用户已存在"})

        User.objects.create_user(username=username, password=password)

        return JsonResponse({"code": 0, "message": "注册成功"})


# =========================
# 登录接口
# =========================
@csrf_exempt
def user_login(request):
    if request.method == "POST":
        data = json.loads(request.body)

        username = data.get("username")
        password = data.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return JsonResponse({
                "code": 0,
                "message": "登录成功",
                "data": {
                    "username": user.username
                }
            })

        return JsonResponse({
            "code": 1,
            "message": "用户名或密码错误"
        })