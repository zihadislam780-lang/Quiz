from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Quiz(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title


class Question(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    question = models.CharField(max_length=300)

    def __str__(self):
        return self.question


class Option(models.Model):
    question = models.ForeignKey(Question,on_delete=models.CASCADE)
    option = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.option


class Participant(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    institution = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Result(models.Model):
    participant = models.ForeignKey(Participant,on_delete=models.CASCADE)
    quiz = models.ForeignKey(Quiz,on_delete=models.CASCADE)
    score = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.participant.name} - {self.quiz.title}"