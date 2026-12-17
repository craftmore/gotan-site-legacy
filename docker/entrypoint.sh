#!/bin/sh

#: Configure application
manage.py collectstatic --noinput
manage.py migrate --noinput

#: Lastly, Run uWSGI webserver
uwsgi --ini /opt/gotan/etc/uwsgi.ini
