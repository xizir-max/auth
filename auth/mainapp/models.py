from django.db import models

class Book(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название')
    def __str__(self):
        return self.name
    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        permissions = [
            ('protected_2_access', 'Дает доступ к странице permission 2')
        ]
class Car(models.Model):
    brand = models.CharField(max_length=200, verbose_name='Бренд')
    def __str__(self):
        return self.brand
    class Meta:
        verbose_name = 'Машина'
        verbose_name_plural = 'Машины'