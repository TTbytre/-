from django.db import models


class Studio(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Genre(models.Model):
    title = models.CharField(max_length=50)

    def __str__(self):
        return self.title


class Game(models.Model):
    title = models.CharField(max_length=100)
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE)
    genres = models.ManyToManyField(Genre, blank=True)
    image = models.ImageField(upload_to='games/', blank=True, null=True)

    def __str__(self):
        return self.title