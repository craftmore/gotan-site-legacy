module "config" {
  source = "../../../shared/config"
}

terraform {
  required_version = ">=0.12.24"

  backend "s3" {
    key = "state-files/environment-tst.tfstate"
  }
}

provider "aws" {
  region = "eu-west-1"
  profile = "go-tan"
  #region  = "${module.config.region}"
  #profile = "${module.config.customer}"
  version = "~> 3.9.0"
}

locals {
  environment = "tst"
}

module "environment" {
  source = "../../../modules/environment"

  region		 = module.config.region
  customer               = module.config.customer
  project                = module.config.project
  environment            = "tst"
  use_shared_vpc_and_alb = module.config.use_shared_vpc_and_alb

  # If you provide exactly one domain, each of the subdomains will be added to that domain in Route53 and ALB.
  # If you provide multiple domains, subdomains must be balanced with the domains; 1 - 1, 2 - 2 etc.

  application_fqdns = [
    "${local.environment}@${module.config.customer}-${module.config.project}.lukkien.com",
  ]

  # Public load balancer whitelist, either taken from the shared config, or overridden for this environment
  user_cidr_blocks = "${module.config.user_cidr_blocks}"

  # Sysops RDS/EC2 access whitelist, either taken from the shared config, or overridden for this environment
  sysops_cidr_blocks = "${module.config.sysops_cidr_blocks}"

  # SSL certificate ID. Only required if using a dedicated load balancer.
  ssl_certificates = [""]

  launch_configuration = {
    instance_type       = "t3.micro"
    detailed_monitoring = false
    monitor_host_memory = false # Optional. Provides memory metrics on the ECS host(s) itself.
  }

  autoscaling_group = {
    min_size                         = 1
    max_size                         = 2
    scaling_threshold_cpu_percentage = 40
    scheduled_in_business_cron       = "0 5 * * mon-fri"  # UTC-0!
    scheduled_out_of_business_cron   = "0 18 * * mon-fri" # UTC-0!
  }

  db_instance = {
    # Set the instance_class to "shared" and remove all other db_instance fields to make use of the shared RDS.
    # A shared RDS instance can be provisioned in the Shared part.
    instance_class = "shared"
  }

  # Creates the default ECS service (suitable for a maximum of one Linux application running on port 80),
  # based on container_definitions_default.json, which must then be present in the Shared part.
  # Remove this block if you want to run custom services, using ../../../modules/service (see samples/service.tf).
  default_ecs_service = {
    application_configuration = "Testing"

    # Must be unique on the load balancer. Remember additional domains will introduce additional rules, with incremented priority.
    base_listener_rule_priority = 900

    # Some projects introduce many subdomains on one domain; site1-tst.domain.com, site2-tst.domain.com etc.
    # DNS records don't support partial wildcards "*-tst.domain.com". ALB listeners rules do. There is a max ALB rule count
    # and they cost money. You can provide e.g. "*-tst,tst" here to override the literal subdomains (used for DNS) above.
    # Comma-separated string, because Terraform limitations.
    listener_rule_subdomains_override = ""

    # Divide manually within container_definitions_default.json if you intend to use multiple containers.
    # Don't assign more CPU units than 460 per vCPU, as they can burst to max 920 units then, reservering
    # the remaining 104 per vCPU for host OS stability. Also reserve some RAM in the same fashion.
    # T3.large and lower all have 2 vCPU's.
    cpu_units = 920
    memory    = 800
  }

  wsgi_auth_credentials = {
    development = "xHg90B22y6J1ObE"
    client      = "Q0rkRbUWla1M5fj"
  }

  application_secrets = {
    SENTRY_PUBLIC_KEY  = "89679252ab0b452684a049a9aecd314e"
    SENTRY_PRIVATE_KEY = "cd8562da56a64e2db3d5062ece05c166"
    SENTRY_PROJECT_ID  = "259"
  }

  logz_lambda_settings = {
    token = "${module.config.logzio_token}"
  }

}
