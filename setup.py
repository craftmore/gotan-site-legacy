import json

from setuptools import Command
from setuptools import find_packages, setup
from setuptools.command.sdist import sdist as _sdist


class sdist(_sdist):
    def run(self):
        self.run_command('npm')
        _sdist.run(self)


class npm(Command):
    user_options = []

    def run(self):
        self.spawn('npm install --ignore-engines --production'.split())

    def initialize_options(self):
        pass

    def finalize_options(self):
        pass


with open('package.json', 'r') as fh:
    package_json = json.load(fh)

docs_require = [
    'sphinx',
    'sphinx_rtd_theme',
]

lint_require = [
    'flake8',
    'isort',
    'black',
]

debug_require = [
    'django-debug-toolbar',
    'ipdb',
]

tests_require = [
    'wagtail-factories',
    'mock',
    'pytest',
    'pytest-cov',
    'pytest-django',
    'pytest-testmon',
    'pytest-watch',
    'tox',
]

setup(
    author=package_json['author'],
    author_email='m.westerhof@lukkien.com',
    name=package_json['name'],
    description=package_json['description'],
    version=package_json['version'],
    url='https://tst.go-tan-website.lukkien.com',
    install_requires=[
        'dj-database-url==2.3.0',
        'django>=6.0,<6.1',
        'django-configurations==2.5.1',
        'sentry-sdk>=2.25,<2.26',
        'django-ses==4.8.2',
        'django-storages[s3]>=1.14,<1.15',
        'requests>=2.33,<2.35',
        'certifi>=2026.10.19',  # emSign/eMudhra CA removal (Oct 2026)
        'pillow>=12.3.0',
        'psycopg2==2.9.10',
        'wagtail>=7.4,<7.5',
        'whitenoise>=6.9,<6.10',
        'wsgi-basic-auth>=1.1,<1.2',
        'django-modeltranslation==0.20.3',
        'wagtail-app-pages==0.3.8',
        'wagtail-generic-chooser==0.7',
        'wagtail-localize>=1.13,<1.14',
        'wagtail-formation==0.2.2',
        'setuptools>=83,<85',
    ],
    extras_require={
        'test': tests_require,
        'docs': docs_require,
        'lint': lint_require,
        'dev': debug_require + tests_require + docs_require + lint_require,
    },
    tests_require=tests_require,
    scripts=['manage.py'],
    package_dir={'': 'src'},
    packages=find_packages('src'),
    include_package_data=True,
    license='',
    classifiers=[
        'Private :: Do Not Upload',
        'License :: Other/proprietary License',
    ],
    zip_safe=False,
    cmdclass={
        'sdist': sdist,
        'npm': npm,
    }
)
