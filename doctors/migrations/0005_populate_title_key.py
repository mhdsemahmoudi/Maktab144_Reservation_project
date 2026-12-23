from django.db import migrations


def populate_title_key(apps, schema_editor):
    Specialty = apps.get_model("doctors", "MedicalSpecialties")
    specialties = Specialty.objects.using(schema_editor.connection.alias)
    seen = {}

    for specialty in specialties.order_by("pk").iterator():
        text = specialty.title.replace("ي", "ی").replace("ك", "ک")
        key = "".join(char for char in text if char.isalpha()).casefold()

        if len(key) > 50:
            raise ValueError(f"title_key is too long for specialty {specialty.pk}")

        if key in seen:
            raise ValueError(
                f"Specialties {seen[key]} and {specialty.pk} have the same title_key."
            )

        seen[key] = specialty.pk
        specialties.filter(pk=specialty.pk).update(title_key=key)


class Migration(migrations.Migration):
    dependencies = [
        ("doctors", "0004_medicalspecialties_title_key"),
    ]

    operations = [
        migrations.RunPython(populate_title_key, migrations.RunPython.noop),
    ]
