3.0.3 (22-10-2026)
==================
- Security: upgraded pip and certifi for the eMudhra / emSign CA certificate incident (https://discuss.python.org/t/information-for-python-users-regarding-emudhra-emsign-ca-certificate-security-incident/109576). certifi now has a floor of 2026.10.19 (emSign roots removed), CI upgrades pip to >= 26.2.2 before installing anything else, and the `python:3.14-alpine` base image already ships pip 26.2.2. Rebuild images after merging.

3.0.2 (14-10-2026)
==================
- Fix site search (500 since 3.0.0): Wagtail 7 removed `wagtail.search.models.Query`; import it from `wagtail.contrib.search_promotions.models` instead. Added regression tests.

3.0.1 (09-10-2026)
==================
- Fix contact/complaint forms: every valid submission crashed with a 500 after validation (no e-mail, no stored submission, form appeared to hang). django-ses 4.4.0 is incompatible with Django 6.0's e-mail API; bumped to 4.8.2 (Django 6 support since 4.6.0) and added a regression test.
- Fix CMS "Product items" edit page (500 since the 2025 upgrade): the custom edit template still extended the removed `modeladmin/edit.html`; now extends `wagtailadmin/generic/edit.html` and links to the product via the `product:edit` viewset URL.

3.0.0 (09-10-2026)
==================
Major maintenance upgrade to restore vendor support (no client-facing feature changes):
- Python 3.12 -> 3.14
- Django 5.1 -> 6.0
- Wagtail 6.3 -> 7.4 LTS (upgraded one feature release at a time)
- Node.js 20 -> 26
- django-modeltranslation 0.19.13 -> 0.20.3; wagtail-localize 1.11 -> 1.13; wagtail-app-pages 0.3.6 -> 0.3.8; wagtail-generic-chooser 0.6.1 -> 0.7; wagtail-formation 0.2.0 -> 0.2.2
- Security bumps: Pillow -> 12.3, requests -> 2.34, setuptools -> 84, js-cookie -> 3.0.8
- Added `django.contrib.postgres` to INSTALLED_APPS (required by Django 6.0 for ArrayField/SearchVectorField)
- PostgreSQL 14 -> 17 (RDS `website-shared-pg17`); cutover steps in docs/pg17-cutover-runbook.md
- Hotfix: `icon` attributes on the product admin viewsets (fixes product detail pages in the CMS)
- Known follow-up: wagtail-formation 0.2.2 hard-pins cryptography==46.0.1 (9 CVEs) and wagtail-generic-chooser==0.7 — needs an internal release to unblock.

2.1.10 (22-09-2026)
==================
- Update logo.

2.1.9 (01-12-2025)
==================
- [MS-1641] Initiate Adform after user accept the cookie.

2.1.8 (03-118-2025)
==================
- [Prio-1] fix the url namespace for the custom widget in Faqcategory chooser.

2.1.7 (25-08-2025)
==================

- [MS-1612](https://lukkien.atlassian.net/browse/MS-1612) Implement TikTok pixel on all sites.

2.1.6 (12-08-2025)
==================

- [MS-1604](https://lukkien.atlassian.net/jira/servicedesk/projects/MS/queues/custom/86/MS-1604) Implement new meta pixel on the sites.


2.0.2 (07-12-2022)
==================
- [MS-965](https://lukkien.atlassian.net/browse/MS-965) Add Food Influencers United script to Recipe detail page

1.0.3 (24-01-2022)
==================

- [MS-711] Use latest product image instead of the first.

1.0.2 (24-01-2022)
==================

- [MS-711] Fix importer for the changed Swedish language codes.


1.0.1 (23-09-2021)
==================

- Added multi language menu


1.0.0 (10-06-2021)
==================

- [MS-401] Fix for the youtube video ebmed.

0.1.5 (09-06-2021)
==================

- [LUMA-11] Bump django-ses from 0.8 to 2.0


0.1.4 (07-01-2020)
==================

- [[MS-222](https://jira.lukkien.com/browse/MS-222)] When the did-you-know block is absent on the recipe page with related products, the used products will align over the recipe content. This fixes the issue.
- Add video block to recipe detail page.


0.1.3 (02-10-2020)
==================

- [[MS-111](https://jira.lukkien.com/browse/MS-111)] Add GTM to base.html so that development for Facebook Pixel can continue

0.1.2 (16-09-2020)
==================

- fixed nutrion ordering


0.1.1 (29-07-2020)
==================

- [66953] Add embed video in recipe pages.
- [67037] Downloadable PDF component.


0.1.0 - In development
======================

 - Initial project setup based on the lukkien/cookiecutter-django template
    - Unit test suite py.test
    - Model factories via factory-boy
    - Implemented tox for ``virtualenv-based automation of test activities``
    - Documentation via Sphinx with sphinx_rtd_theme- Including django-wagtail
