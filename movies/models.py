from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    poster = models.ImageField(upload_to='posters/', verbose_name="Постер")
    year = models.IntegerField(verbose_name="Год выпуска")

    def __str__(self):
        return self.title
