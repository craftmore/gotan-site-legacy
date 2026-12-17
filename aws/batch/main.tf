module "batchconfig" {
  source = "./batchconfig"
}

terraform {
  required_version = ">=0.13.6"

  backend "s3" {
    key = "state-files/batch.tfstate"
  }
}

provider "aws" {
  region = module.batchconfig.region
  profile = module.batchconfig.customer
}

module "aws_batch_pgdump_main" {
  source = "git::ssh://git@git.lukkien.com/terraform/aws-batch-modules.git//postgres_main?ref=latest"

  customer = module.batchconfig.customer
  region = module.batchconfig.region
  project = module.batchconfig.project
  rds_password_length = module.batchconfig.rds_password_length
  lifecycle_policy_days = module.batchconfig.lifecycle_policy_days
  shared_name = module.batchconfig.shared_name
  shared_env = module.batchconfig.shared_env
  private_env = module.batchconfig.private_env
  custom_dbs = module.batchconfig.custom_dbs
  custom_vpcs = module.batchconfig.custom_vpcs
}
