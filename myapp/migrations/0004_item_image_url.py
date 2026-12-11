from django.db import migrations, models


def move_existing_image_urls(apps, schema_editor):
    Item = apps.get_model("myapp", "Item")
    database = schema_editor.connection.alias
    for item in Item.objects.using(database).all().iterator():
        current_image = str(item.image or "")
        if current_image.startswith(("http://", "https://")):
            item.image_url = current_image
            item.image = ""
            item.save(using=database, update_fields=["image", "image_url"])


def restore_existing_image_urls(apps, schema_editor):
    Item = apps.get_model("myapp", "Item")
    database = schema_editor.connection.alias
    for item in Item.objects.using(database).all().iterator():
        if item.image_url:
            item.image = item.image_url
            item.image_url = ""
            item.save(using=database, update_fields=["image", "image_url"])


class Migration(migrations.Migration):

    dependencies = [
        ("myapp", "0003_item_image"),
    ]

    operations = [
        migrations.AddField(
            model_name="item",
            name="image_url",
            field=models.URLField(blank=True),
        ),
        migrations.RunPython(move_existing_image_urls, restore_existing_image_urls),
    ]
