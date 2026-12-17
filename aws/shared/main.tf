module "config" {
  source = "./config"
}

terraform {
  required_version = ">=0.12.3"

  backend "s3" {
    key = "state-files/shared.tfstate"
  }
}

provider "aws" {
  region = "eu-west-1"
  profile = "go-tan"
  #region  = "${module.config.region}"
  #profile = "${module.config.customer}"
  version = "2.7"
}


# These are mandatory resources in order to set up the project within the account

module "shared_hosted_zone" {
  source  = "../modules/route53"
  domains = "${module.config.domains}"
}

# End mandatory resources


# These resources are optional; provisioning depends on your config settings.

module "shared_key" {
  source  = "../modules/key"
  enabled = "${module.config.use_ecs_and_ec2}"

  project = "${module.config.project}"
  path    = "${path.cwd}/files"
}

module "shared_ecr" {
  source  = "../modules/ecs/ecr"
  enabled = "${module.config.use_ecs_and_ec2}"

  project      = "${module.config.project}"
  repositories = "${module.config.ecs_repositories}"
}

module "shared_vpc" {
  source  = "../modules/vpc"
  enabled = "${module.config.use_shared_vpc_and_alb}"

  project     = "${module.config.project}"
  environment = "shared"
}

module "shared_alb" {
  source           = "../modules/alb"
  enabled          = "${module.config.use_shared_vpc_and_alb}"
  customer         = "${module.config.customer}"
  project          = "${module.config.project}"
  environment      = "shared"
  subnet_ids       = "${module.shared_vpc.subnet_ids}"
  vpc_id           = "${module.shared_vpc.vpc_id}"
  ssl_certificates = "${module.config.ssl_certificates}"
  user_cidr_blocks = "${module.config.user_cidr_blocks}"
}

module "shared_rds" {
  source              = "../modules/rds"
  enabled             = "${module.config.use_shared_vpc_and_alb && module.config.use_shared_rds}"
  engine_version      = "12.5"
  project             = "${module.config.project}"
  environment         = "shared"
  publicly_accessible = true

  vpc_id             = "${module.shared_vpc.vpc_id}"
  subnet_ids         = "${module.shared_vpc.subnet_ids}"
  sysops_cidr_blocks = "${module.config.sysops_cidr_blocks}"


  # Only customize paramaters below this line
  instance_class        = "db.t3.micro"
  allocated_storage     = 20
  backup_retention_days = 14
  multi_az              = false
  skip_final_snapshot   = false
  logzio_token = module.config.logzio_token
}

# End optional resources

module "ses_domains" {
  source  = "../modules/ses"
  domains = "${module.config.domains}"
}

module "txt_gotan_com_TXT" {
  source = "../modules/route53/record"
  name   = ""
  domain = "go-tan.com"
  type   = "TXT"
  ttl    = "600"
  records = [
    "facebook-domain-verification=pyfekv3cvyr6rq5cckc56r453gunn5"
  ]
}
