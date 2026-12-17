# gotan settings

Settings for this project are managed via `django-configurations`, this allows us to configure settings via `Python` 
classes, which makes it easier and more `DRY` to extend and inherit settings between different environments.


## Local settings override

Overriding settings locally can easily be done by creating a `local.py` file which can contain a plain `Python` class 
called `LocalSettings` that allows you to add, change or modify settings

```python

    class LocalSettings:
        DEBUG = True  
        DEBUG_TOOLBAR_ENABLED = True

        NEW_SETTING_KEY = 'value'

        @property
        def INSTALLED_APPS(self):
            return super().INSTALLED_APPS + [
                'debug_toolbar'
            ]

```

### Docker settings

To run the docker locally you have to replace the LocalSettings class above in your local.py file.
To the one below.

```python
    class LocalSettings:
        DEBUG = True  
        DEBUG_TOOLBAR_ENABLED = False

        NEW_SETTING_KEY = 'value'

        DATABASES = {
            'default': {
                'ENGINE': 'django.db.backends.postgresql_psycopg2',
                'NAME': 'postgres',
                'USER': 'postgres',
                'HOST': 'db',
                'PORT': 5432,
            }
        }

```
