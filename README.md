pipenv shell
pipenv install Django
py -m django --version
mkdir research_ops_be
django-admin startproject api_core research_ops_be
cd research_ops_be
py manage.py runserver
py manage.py migrate
pipenv install djangorestframework
py manage.py startapp organizations
py manage.py makemigrations organizations
py manage.py makemigrations organizations
py manage.py migrate
