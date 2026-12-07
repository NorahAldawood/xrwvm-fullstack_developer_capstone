#!/bin/bash

python3 manage.py makemigrations djangoapp --noinput
python3 manage.py migrate --noinput
python3 manage.py collectstatic --noinput

exec "$@"
