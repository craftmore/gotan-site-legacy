# gotan



## Requirements

 * Python 3.12
 * PostgreSQL >= 14


## Installation

Create a virtualenv (assuming you have virtualenvwrapper installed)

    mkvirtualenv gotan

Make sure you are in the right Node environment, using NVM:

    nvm use

Create the database using postgres:
   
    createdb gotan

To install the required python and node dependencies run:

    make develop

A superuser can be created via

    ./manage.py createsuperuser

## Development

After creating a feature make sure the `CHANGELOG.md` gets updated with the new feature.
When issuing a release make sure the version number in `package.json` gets bumped.

### Running tests

To run the complete test suite, first make sure to run the database container

    make create_tox_db

and use

    make test


For quickly running the tests, with keeping the database intact use

    make qt

To determine the actual test coverage use

    make coverage

Optionally, kill the database container when done testing

    make kill_tox_db


### Linting

Make sure your project is linted using `flake8` this can be checked via

    make lint

Make sure the frontend is linted using `eslint` and `stylelint` this can be checked via

    npm run lint

### Import Sorting

Make sure your imports are sorted via `isort` to do this use

    make isort

### Documentation

This project should be documented using `Sphinx` source files are located in the /docs/ folder.
To generate a build of the documentation use

    make docs

### Translations

*Note: gettext should be installed before using this `brew install gettext && brew link --force gettext`*

Translations are included via .po and .mo files, translated via `gettext`.
Make sure all text within this project is in `English` and translated via `gettext`.

To collect all `translatable` strings in the project use

    make makemessages

The .po files will be created `src/gotan/locale/**/django.po` by this and can be edited with a text editor or [PoEdit](https://poedit.net/).
After translating these files you can generate the compiled .mo files using

	make compilemessages

### Docker

To run the project in your local docker environment do the following steps:

    1. Make a local.py in your settings folder(read the README.md in the settings folder)
    2. Run the command `make local-docker-run`
    3. go to 127.0.0.1:8000
    
This is a clean setup so you don't even have a superuser account.

    To make an superuser account follow the steps below:
    1. Run the command `make local-docker-ssh`
    2. Run the command `manage.py createsuperuser`
    3. go to 127.0.0.1:8000/cms and login
