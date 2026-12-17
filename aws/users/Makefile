default: init

init:
	terraform init -backend-config=files/backend.conf

initdebug:
	TF_LOG=trace terraform init -backend-config=files/backend.conf

apply:
	terraform apply

applydebug:
	TF_LOG=trace terraform apply
