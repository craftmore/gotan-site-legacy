default: key credentials configbucket init

init:
	terraform init -backend-config=files/backend.conf

initdebug:
	TF_LOG=trace terraform init -backend-config=files/backend.conf

apply:
	terraform apply

applydebug:
	TF_LOG=trace terraform apply

key:
	$(info ** Generating an SSH access key which allows you to access EC2 instances. Passphrase is mandatory and MUST be shared with sysops.)
	ssh-keygen -t rsa -f files/website-aws

credentials:
	$(info ** Generating your go-tan AWS account access profile, to allow the AWS CLI to work. Get these values from sysops. Use `eu-west-1` for region and `json` for output format.)
	aws configure --profile go-tan

configbucket:
	$(info ** Generating S3 bucket to store the Terraform statefiles.)
	aws s3api create-bucket --bucket go-tan-website-config --profile go-tan --create-bucket-configuration LocationConstraint=eu-west-1