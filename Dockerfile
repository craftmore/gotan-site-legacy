FROM python:3.14-alpine
LABEL maintainer="Lukkien <m.westerhof@lukkien.com>"

WORKDIR /opt/gotan/
ENV DJANGO_ENV_FILE /opt/gotan/etc/application.settings

RUN apk update && \
    apk add curl mailcap gettext make postgresql-dev musl-dev gcc linux-headers libjpeg-turbo-dev zlib-dev libffi-dev

ADD ./dist /tmp
ADD ./docker /opt/gotan/etc

RUN chmod +x /opt/gotan/etc/entrypoint.sh && \
    pip install --upgrade uwsgi `find /tmp/ -name '*.tar.gz' | tail -1`

EXPOSE 80

ENTRYPOINT /opt/gotan/etc/entrypoint.sh
