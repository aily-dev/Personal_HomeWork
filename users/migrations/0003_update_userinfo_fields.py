from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0002_alter_userinfo_id'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='userinfo',
            name='full_name',
        ),
        migrations.AddField(
            model_name='userinfo',
            name='name',
            field=models.CharField(default='', max_length=50),
            preserve_default=False,
        ),
        migrations.RenameField(
            model_name='userinfo',
            old_name='phone_number',
            new_name='phone',
        ),
        migrations.AlterField(
            model_name='userinfo',
            name='email',
            field=models.CharField(max_length=254),
        ),
    ]
