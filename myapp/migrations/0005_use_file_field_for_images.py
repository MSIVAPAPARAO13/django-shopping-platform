import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("myapp", "0004_item_image_url"),
    ]

    operations = [
        migrations.AlterField(
            model_name="item",
            name="image",
            field=models.FileField(
                blank=True,
                upload_to="items/",
                validators=[
                    django.core.validators.FileExtensionValidator(
                        allowed_extensions=["jpg", "jpeg", "png", "gif", "webp"]
                    )
                ],
            ),
        ),
    ]
