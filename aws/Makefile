.PHONY: modules shared environment users batch

TERRAFORM_MODULE_VERSION=1.4.2
#1.3.6 +

requirements:
	pip install cookiecutter awscli

modules:
	$(info ** Cleaning modules folder)
	@rm -rf modules
	$(info ** Using Terraform modules version ${TERRAFORM_MODULE_VERSION})
	$(info ** Edit var "TERRAFORM_MODULE_BRANCH" in the makefile to use a different version of the AWS Terraform modules)
	@git clone --single-branch -b ${TERRAFORM_MODULE_VERSION} git@git.lukkien.com:terraform/aws-django-modules modules
	@rm -rf modules/.git

shared:
	@echo "\n** Generating shared account terraform files. NB:"
	@echo "  - Make sure Sysops has provided the following:"
	@echo "  - SSL certificate ID"
	@echo "  - AWS account acces / secret keys"
	@echo "  - Make sure you have run \"make modules\" first. \"shared\", \"ecs-environment\" and \"static-environment\" depend on these modules."
	@echo "  - You can edit the \"make modules\" command in order to use a different version of the modules. May require changes to your main.tf files.\n"
	@read -n 1 -s -r -p "Press any key to continue"
	@echo "\n"
	@cookiecutter git@git.lukkien.com:cookiecutters/aws-django-shared.git

ecs-environment:
	@echo "\n** Generating ECS environment. NB:"
	@echo "  - Make sure you have run \"make shared\" and \"make modules\" from the AWS root folder first. Environments depend on those files."
	@echo "  - Domain and subdomain are optional. If not provided, a name will be used automatically: [env].blinklane-website.lukkien.com."
	@echo "  - Only provide \"ssl_certificate\" if you are not using a shared VPC and Load Balancer.\n"
	@read -n 1 -s -r -p "Press any key to continue"
	@echo "\n"
	@mkdir -p environments/ecs
	@cd environments/ecs && cookiecutter git@git.lukkien.com:cookiecutters/aws-django-environment.git

batch:
	@echo "\n** Generating environment. NB:"
	@echo "  - Make sure you have run \"make shared\" and \"make modules\" from the AWS root folder first. Environments depend on those files."
	@read -n 1 -s -r -p "Press any key to continue"
	@echo "\n"
	@cookiecutter git@git.lukkien.com:cookiecutters/aws-batch.git

users:
	@echo "\n** Generating Users module. NB:"
	@echo "  - Make sure you have run \"make shared\" and \"make modules\" from the AWS root folder first. Making users and groups depends on those files."
	@read -n 1 -s -r -p "Press any key to continue"
	@echo "\n"
	@cookiecutter git@git.lukkien.com:cookiecutters/aws-users.git
