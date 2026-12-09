from django.db import migrations


def update_parachute_url(apps, schema_editor):
    Project = apps.get_model("projects", "Project")
    Project.objects.using(schema_editor.connection.alias).filter(slug="parachute").update(
        demo_url="https://parachutefiles.com/"
    )


class Migration(migrations.Migration):
    dependencies = [
        ("projects", "0003_update_nook_demo_url"),
    ]

    operations = [migrations.RunPython(update_parachute_url, migrations.RunPython.noop)]
