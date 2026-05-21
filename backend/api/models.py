from django.db import models


# 聊天记录表
class ChatHistory(models.Model):
    question = models.TextField("用户问题")
    answer = models.TextField("AI回答")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question


# 药品表
class Drug(models.Model):
    name = models.CharField(max_length=100)
    effect = models.TextField()
    usage = models.TextField()

    def __str__(self):
        return self.name