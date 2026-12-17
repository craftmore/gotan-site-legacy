module "userconfig" {
  source = "./userconfig"
}

terraform {
  required_version = ">=0.13.6"

  backend "s3" {
    key = "state-files/users.tfstate"
  }
}

provider "aws" {
  region = module.userconfig.region
  profile = module.userconfig.customer
  version = "2.7"
}

module "ssm_configuration" { # modules v1.4 and higher
    source = "git::ssh://git@git.lukkien.com/terraform/aws-user-modules.git//ssm?ref=master"
}

#IAM settings
module "shared_iam_users" {
  source                            = "git::ssh://git@git.lukkien.com/terraform/aws-user-modules.git//iam_users?ref=master"
  admin_user_list                   = module.userconfig.admin_user_list
  developer_user_list               = module.userconfig.developer_user_list
  sales_and_management_user_list    = module.userconfig.sales_and_management_user_list
  external_user_list                = module.userconfig.external_user_list
  designer_user_list                = module.userconfig.designer_user_list
  developer_power_user_list         = module.userconfig.developer_power_user_list
  route53_admin_user_list           = module.userconfig.route53_admin_user_list
  allow_password_change_without_mfa = true
}
