
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('Moon_Airline', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='booking',
            name='travel_date',
            field=models.DateField(default="2026-01-01"),
            preserve_default=False,
        ),
        migrations.AlterField(
            model_name='booking',
            name='card_number',
            field=models.CharField(max_length=16),
        ),
        migrations.AlterField(
            model_name='booking',
            name='cvv',
            field=models.CharField(max_length=3),
        ),
    ]
