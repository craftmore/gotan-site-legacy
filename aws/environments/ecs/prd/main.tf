module "config" {
  source = "../../../shared/config"
}

terraform {
  required_version = ">=0.13.6"

  backend "s3" {
    key = "state-files/environment-prd.tfstate"
  }
}

provider "aws" {

  region = "eu-west-1"
  profile = "go-tan"
  #region = "${module.config.region}"
  #profile = "${module.config.customer}"
  version = "~> 3.9.0"
}

locals {
  environment = "prd"
}

#Note: the environment was deployed with master branch modules, and the correct RDS password length is 8
module "environment" {
  source = "../../../modules/environment"

  region = module.config.region
  customer = module.config.customer
  project = module.config.project
  environment = "prd"
  use_shared_vpc_and_alb = module.config.use_shared_vpc_and_alb

  # If you provide exactly one domain, each of the subdomains will be added to that domain in Route53 and ALB.
  # If you provide multiple domains, subdomains must be balanced with the domains; 1 - 1, 2 - 2 etc.
  application_fqdns = [
    "${local.environment}@${module.config.customer}-${module.config.project}.lukkien.com",
    "www@go-tan.com",
    "www@go-tanprofessional.nl",
  ]

  cloudfront_custom_caches = "${formatlist("%s.%s/static", "www", "go-tan.com")}"
  # Public load balancer whitelist, either taken from the shared config, or overridden for this environment
  user_cidr_blocks = "${module.config.user_cidr_blocks}"

  # Sysops RDS/EC2 access whitelist, either taken from the shared config, or overridden for this environment
  sysops_cidr_blocks = "${module.config.sysops_cidr_blocks}"

  # SSL certificate ID. Only required if using a dedicated load balancer.
  ssl_certificates = [""]

  launch_configuration = {
    instance_type = "t3.small"
    detailed_monitoring = false
    monitor_host_memory = false # Optional. Provides memory metrics on the ECS host(s) itself.
  }

  autoscaling_group = {
    min_size = 2
    max_size = 4
    scaling_threshold_cpu_percentage = 40
    scheduled_in_business_cron = "" # UTC-0!
    scheduled_out_of_business_cron = "" # UTC-0!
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
    application_configuration = "Production"

    # Must be unique on the load balancer. Remember additional domains will introduce additional rules, with incremented priority.
    base_listener_rule_priority = 700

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
    memory = 800
  }
  wsgi_auth_credentials = {

  }

  application_secrets = {
    SENTRY_PRIVATE_KEY = "0eadaba8fd174485a31815ba31603bc5"
    SENTRY_PUBLIC_KEY = "82e35bd91b7b444983b822dee6d9722e"
    SENTRY_PROJECT_ID = "261"
  }

  logz_lambda_settings = {
    token = "${module.config.logzio_token}"
  }

}


module "go-tan-nl-redirect-to-com" {
   source = "../../../modules/redirect"
    ssl_certificate = "e60b0c94-735b-443c-a425-614bf262802c"
    # use_existing_hosted_zones = true
    domains = ["go-tan.nl","www@go-tan.nl"]
    target = "https://www.go-tan.com/nl"
 }

####module below for go-tanprofessional not required due to redirect taking place at transip
 # module "go-tan-prof-redirect-to-com" {
 #    source = "../../../modules/redirect"
 #     ssl_certificate = "dfcbf797-0fab-42a9-a86c-5604aacac6af"
 #     use_existing_hosted_zones = true
 #     domains = ["go-tanprofessional.nl"]
 #     target = "https://www.go-tan.com/nl/professionals"
 #  }

####BEGIN GO-TAN.NL DNS RECORDS#####
//go-tan.nl is hosted at xs4all.nl with delegated namservers to aws
//go-tanprofessional hosted at transip - needs redirect via .htaccess
//go-tan.com is hosted at combell.nl and redirect to www should be set up there

data "aws_route53_zone" "go-tan_nl_zone" {
  name = "go-tan.nl"
}
####MX RECORDS####
module "go-tan_nl_MX" {
  source = "../../../modules/route53/record"
  domain = "go-tan.nl"
  type = "MX"
  records = [
    "0 	gotan-nl0e.mail.protection.outlook.com.",
    ]
}


####A RECORDS####
# module "www_go-tan_nl_A" {
#   source = "../../../modules/route53/record"
#   name = "www"
#   domain = "go-tan.nl"
#   type = "A"
#   records = [
#     "149.210.184.111"
#     ]
# }  this is the old record

# module "go-tan_nl_A" {
#   source = "../../../modules/route53/record"
#   name = ""
#   domain = "go-tan.nl"
#   type = "A"
#   records = [
#     "149.210.184.111"
#     ]
# } old

module "shop_go-tan_nl_A" {
  source = "../../../modules/route53/record"
  name = "shop"
  domain = "go-tan.nl"
  type = "A"
  records = [
    "185.133.88.167"
    ]
}

module "bsmtp_go-tan_nl_A" {
  source = "../../../modules/route53/record"
  name = "bsmtp"
  domain = "go-tan.nl"
  type = "A"
  records = [
    "82.161.142.121"
    ]
}

module "mail_go-tan_nl_A" {
  source = "../../../modules/route53/record"
  name = "mail"
  domain = "go-tan.nl"
  type = "A"
  records = [
    "82.161.142.121"
    ]
}

# module "webmail_go-tan_nl_A" {
#   source = "../../../modules/route53/record"
#   name = "webmail"
#   domain = "go-tan.nl"
#   type = "A"
#   records = [
#     "178.238.100.241"
#     ]
# }

module "duo_go-tan_nl_A" {
  source = "../../../modules/route53/record"
  name = "duo"
  domain = "go-tan.nl"
  type = "A"
  records = [
    "178.238.100.242"
    ]
}

module "portal_go-tan_nl_A" {
  source = "../../../modules/route53/record"
  name = "portal"
  domain = "go-tan.nl"
  type = "A"
  records = [
    "92.64.239.206"
    ]
}

module "ftps_go-tan_nl_A" {
  source = "../../../modules/route53/record"
  name = "ftps"
  domain = "go-tan.nl"
  type = "A"
  records = [
    "92.64.239.205"
    ]
}

module "tijd_go-tan_nl_A" {
  source = "../../../modules/route53/record"
  name = "tijd"
  domain = "go-tan.nl"
  type = "A"
  records = [
    "92.64.239.205"
    ]
}

module "camsrv1_go-tan_nl_A" {
  source = "../../../modules/route53/record"
  name = "camsrv1"
  domain = "go-tan.nl"
  type = "A"
  records = [
    "92.64.239.202"
    ]
}

module "camsrv2_go-tan_nl_A" {
  source = "../../../modules/route53/record"
  name = "camsrv2"
  domain = "go-tan.nl"
  type = "A"
  records = [
    "92.64.239.202"
    ]
}

module "camsrv3_go-tan_nl_A" {
  source = "../../../modules/route53/record"
  name = "camsrv3"
  domain = "go-tan.nl"
  type = "A"
  records = [
    "92.64.239.134"
    ]
}


module "camsrv4_go-tan_nl_A" {
  source = "../../../modules/route53/record"
  name = "camsrv4"
  domain = "go-tan.nl"
  type = "A"
  records = [
    "92.64.239.202"
    ]
}

# module "office_go-tan_nl_A" {
#   source = "../../../modules/route53/record"
#   name = "office"
#   domain = "go-tan.nl"
#   type = "A"
#   records = [
#     "217.67.226.244"
#     ]
# }


#####CNAME RECORDS######
module "go-tan_nl_CNAME_autodiscover" {
  source = "../../../modules/route53/record"
  name = "autodiscover"
  domain = "go-tan.nl"
  type = "CNAME"
  records = [
    "autodiscover.outlook.com."
    ]
}

module "go-tan_nl_CNAME_msoid" {
  source = "../../../modules/route53/record"
  name = "msoid"
  domain = "go-tan.nl"
  type = "CNAME"
  records = [
    "clientconfig.microsoftonline-p.net."
    ]
}

module "go-tan_nl_CNAME_enterpriseenrollment" {
  source = "../../../modules/route53/record"
  name = "enterpriseenrollment"
  domain = "go-tan.nl"
  type = "CNAME"
  records = [
    "enterpriseenrollment.manage.microsoft.com."
    ]
}


module "go-tan_nl_CNAME_enterpriseregistration" {
  source = "../../../modules/route53/record"
  name = "enterpriseregistration"
  domain = "go-tan.nl"
  type = "CNAME"
  records = [
    "enterpriseregistration.windows.net."
    ]
}

module "go-tan_nl_CNAME_actie" {
  source = "../../../modules/route53/record"
  name = "actie"
  domain = "go-tan.nl"
  type = "CNAME"
  records = [
    "gotanslicegame.lwprod.nl."
    ]
}

module "go-tan_nl_CNAME_pim" {
  source = "../../../modules/route53/record"
  name = "pim"
  domain = "go-tan.nl"
  type = "CNAME"
  records = [
    "inrivereuw.productmarketingcloud.com."
    ]
}

module "go-tan_nl_CNAME_sip" {
  source = "../../../modules/route53/record"
  name = "sip"
  domain = "go-tan.nl"
  type = "CNAME"
  records = [
    "sipdir.online.lync.com."
    ]
}

module "go-tan_nl_CNAME_lyncdiscover" {
  source = "../../../modules/route53/record"
  name = "lyncdiscover"
  domain = "go-tan.nl"
  type = "CNAME"
  records = [
    "webdir.online.lync.com."
    ]
}

module "go-tan_nl_SRV_sip" {
  source = "../../../modules/route53/record"
  name = "_sip._tls"
  domain = "go-tan.nl"
  type = "SRV"
  records = [
    "100 1 443 sipdir.online.lync.com."
    ]
}

module "go-tan_nl_SRV_sipfed" {
  source = "../../../modules/route53/record"
  name = "_sipfederationtls._tcp"
  domain = "go-tan.nl"
  type = "SRV"
  records = [
    "100 1 5061 sipfed.online.lync.com."
    ]
}
