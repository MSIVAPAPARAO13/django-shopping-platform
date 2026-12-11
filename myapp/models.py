from django.db import models
from django.core.validators import FileExtensionValidator

# Create your models here.
class Item(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.FileField(
        upload_to="items/",
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=["jpg", "jpeg", "png", "gif", "webp"])],
    )
    image_url = models.URLField(blank=True)
    def __str__(self):
        return self.name
