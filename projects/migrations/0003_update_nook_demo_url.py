from django.db import migrations


def update_nook_url(apps, schema_editor):
    Project = apps.get_model("projects", "Project")
    Project.objects.using(schema_editor.connection.alias).filter(slug="nook").update(
        demo_url="https://nookroom.onrender.com/"
    )


class Migration(migrations.Migration):
    dependencies = [
        ("projects", "0002_project_download_url_alter_project_contribution_and_more"),
    ]

    operations = [migrations.RunPython(update_nook_url, migrations.RunPython.noop)]
