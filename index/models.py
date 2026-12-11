from django.db import models
from datetime import date

class Client(models.Model):
    surname = models.CharField(max_length=35, verbose_name="Фамилия")
    name = models.CharField(max_length=20, verbose_name="Имя")
    patronymic = models.CharField(max_length=35, verbose_name="Отчество")
    birth_date = models.DateField(verbose_name="Дата рождения")

    def is_adult(self):
        today = date.today()
        age = today.year - self.birth_date.year - (
            (today.month, today.day) < (self.birth_date.month, self.birth_date.day)
        )
        return age >= 18

    def __str__(self):
        return f"{self.surname} {self.name} {self.patronymic}"