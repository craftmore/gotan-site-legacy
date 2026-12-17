.PHONY: docs ecs-deploy-tst ecs-deploy-acc ecs-deploy-prd ecs-deploy

TAG = $(shell node -pe 'require("./package.json").version')
TAG_EXISTS := $(shell git ls-remote --tags -q origin refs/tags/$(TAG))
PROJECT = $(shell node -pe 'require("./package.json").name')
SHELL = /bin/bash


AWS_REGION = "eu-west-1"
AWS_PROFILE = "go-tan"
AWS_ECR_REPOSITORY = "787114589912.dkr.ecr.eu-west-1.amazonaws.com/website-default"
AWS_ECR_REPOSITORY_NAME = "website-default"


default: help

define BROWSER_PYSCRIPT
import os, webbrowser, sys
try:
	from urllib import pathname2url
except:
	from urllib.request import pathname2url

webbrowser.open("file://" + pathname2url(os.path.abspath(sys.argv[1])))
endef
export BROWSER_PYSCRIPT

BROWSER := python -c "$$BROWSER_PYSCRIPT"

# COLORS
GREEN  := $(shell tput -Txterm setaf 2)
YELLOW := $(shell tput -Txterm setaf 3)
WHITE  := $(shell tput -Txterm setaf 7)
RESET  := $(shell tput -Txterm sgr0)

TARGET_MAX_CHAR_NUM=20

## Show help
help:
	@echo ''
	@echo 'Usage:'
	@echo '  ${YELLOW}make ${GREEN}<target>${RESET}'
	@echo ''
	@echo 'Targets:'
	@awk '/^[a-zA-Z\-\_0-9]+:/ { \
		helpMessage = match(lastLine, /^## (.*)/); \
		if (helpMessage) { \
			helpCommand = substr($$1, 0, index($$1, ":")); \
			helpMessage = substr(lastLine, RSTART + 3, RLENGTH); \
			printf "  ${YELLOW}%-$(TARGET_MAX_CHAR_NUM)s ${GREEN}%s${RESET}\n", helpCommand, helpMessage; \
		} \
	} \
	{ lastLine = $$0 }' $(MAKEFILE_LIST)
	@echo ''

## Cleanup the codebase from temp files
clean:
	@find . -name '*.pyc' | xargs rm -rf
	@find . -name '*.egg-info' | xargs rm -rf

## Validate if the current project version is already tagged
validate_version:
	@if [ ! -z "$(TAG_EXISTS)" ]; then echo "Error: tag ($(TAG)) already exists, please bump your package.json version accordingly."; exit 1; fi;

## Install back-end requirements
requirements:
	@pip install -e .[dev]

## Build back-end
backend: requirements
	python manage.py migrate

## Build front-end
frontend:
	npm install

## Build frontend and backend
develop: clean frontend backend

## Run complete test suite, with new DB
test:
	py.test tests/

create_tox_db:
	docker start gotan_test || docker run --name gotan_test -e POSTGRES_PASSWORD=gotan -e POSTGRES_USER=gotan -e POSTGRES_DB=gotan -p 12345:5432 -d postgres

kill_tox_db:
	-docker kill gotan_test

## Quickly run tests, with same DB
qt:
	py.test -q --reuse-db tests/gotan

## Only run tests affected by recent changes
testmon:
	py.test --testmon

## Automatic re-execution tests on every file change with pytest-watch
w-testmon:
	ptw -- --testmon

## Run tests and open coverage report
coverage:
	@coverage run --source gotan -m py.test -q --reuse-db --tb=short tests/gotan
	@coverage report -m
	@coverage html
	@$(BROWSER) htmlcov/index.html

## Check your code for style errors
lint:
	@black -S --check src/ tests/
	@flake8 src/ tests/
	@isort --check-only src/ tests/

## Sort python imports automatically, be carefull!
format:
	@black -S src/ tests/
	@isort src/ tests/

## Generate and open documentation
docs:
	@make -C docs html
	@$(BROWSER) docs/build/html/index.html

## Collect all gettext translatable strings
makemessages:
	cd src/gotan && python ../../manage.py makemessages -a

## Compile all translated gettext strings
compilemessages:
	cd src/gotan && python ../../manage.py compilemessages

## Clean up all previous generated packages
clean_dist:
	rm -rf ./dist/*

## Build installable Python package
package: clean_dist
	python setup.py sdist

## Build Docker container
docker-build: package
	docker build -t $(PROJECT) .

## Run docker container locally
local-docker-run: docker-build
	docker-compose up --build

## SSH into local (running) docker container
local-docker-ssh:
	docker exec -it $(PROJECT) /bin/sh

## Destroy and remove local docker container
local-docker-destroy:
	@docker kill $(PROJECT)
	@docker rm -f $(PROJECT)
	@docker rmi -f $(PROJECT)


# Amazon Web Services - Docker Build & Push to ECS
aws-docker-login:
	`aws ecr get-login --no-include-email --profile $(AWS_PROFILE) --region $(AWS_REGION)`

aws-docker-tag: docker-build aws-docker-login
	docker tag $(PROJECT) $(AWS_ECR_REPOSITORY):$(TAG)

aws-docker-push: aws-docker-tag
	docker push $(AWS_ECR_REPOSITORY):$(TAG)
	@make aws-delete-untagged-images

aws-delete-untagged-images:  ## Remove untagged images from the ECR repository
	@aws ecr list-images --region $(AWS_REGION) --profile $(AWS_PROFILE) --repository-name $(AWS_ECR_REPOSITORY_NAME) --filter 'tagStatus=UNTAGGED' --query 'imageIds[*]' --output text | while read line; do aws ecr batch-delete-image --region $(AWS_REGION) --profile $(AWS_PROFILE) --repository-name $(AWS_ECR_REPOSITORY_NAME) --image-ids imageDigest=$$line; done


# Amazon Web Services - Deployment
ecs-deploy-tst: ECS_PROJECT = website-tst
ecs-deploy-tst: ecs-deploy ## Deploy the Docker image to the tst environment

ecs-deploy-acc: ECS_PROJECT = website-acc
ecs-deploy-acc: ecs-deploy ## Deploy the Docker image to the acc environment

ecs-deploy-prd: ECS_PROJECT = website-prd
ecs-deploy-prd: ecs-deploy ## Deploy the Docker image to the prd environment

ecs-deploy:
	@if [ -z "$(ECS_PROJECT)" ]; then echo "Error: ecs-deploy cannot be executed without an explicit ECS_PROJECT target"; exit 1; fi;
	@virtualenv .
	@bin/pip install ecs-deploy
	@bin/ecs deploy $(ECS_PROJECT) $(ECS_PROJECT)-default --profile $(AWS_PROFILE) --region $(AWS_REGION) --timeout 900 --tag $(TAG) -i $(AWS_ECR_REPOSITORY_NAME) $(AWS_ECR_REPOSITORY):$(TAG)

