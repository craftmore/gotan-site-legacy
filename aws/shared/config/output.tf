# This is the config for the generic part of your AWS account/project.
# You can create multiple of such projects within a single customer AWS account if you like.

output "customer" {
  # Name of the customer.
  # Must be URL-friendly, as it is used as part of the domain name.
  # Also used as AWS profile (make sure you've got that profile in ~/.aws/credentials)
  value = "go-tan"
}

output "project" {
  # Name of the project. Must be URL-friendly, as it is used as part of the domain name.
  value = "website"
}

output "region" {
  # The region used for your resources. Changing this will also need a change in files/backend.conf.
  value = "eu-west-1"
}

output "ecs_repositories" {
  # Which Docker repositories do you need? Specify the names here.
  # Note that in AWS, each repo name will be prefixed by the project, e.g.: myproject-django.
  # If you intend to run multiple applications (services), provide additional repo's here.
  # If you just want the single default public ECS service (e.g. any Django site with just one public container),
  # make sure there is exactly one entry here, called "default".
  value = [
    "default"
  ]
}

output "domains" {
  # Define the domains you intend to use. This facilitates the following:
  # - creates a Route53 hosted zone for each domain
  # - you can select one of these domains for one or multiple environments,
  #   which will then receive additional routing rules from that environment.
  # Note that sysops will need to link the actual domains to these hosted zones.
  value = [
    "go-tan-website.lukkien.com",
    "go-tan.com",
    "go-tan.nl",
    "go-tanprofessional.nl",
  ]
}

output "ssl_certificates" {
  # Sysops needs to provide you with these ID's (or placeholder ID's), which each represent an SSL certificate.
  # Can be any type; wildcard, single domain, multi domain.
  # Please use a max of 2048 bits encryption.
  #
  # Just use the ID of the ACM certificate, e.g. "89767d2d-4181-4c60-80e3-3aee1d6336c6"
  #
  # This entry is only used if you opt for the shared VPC/load balancer option (see main.tf and the environments),
  # in which case you need to provide all of the SSL certificates for all domains here.
  # These will be attached to the shared load balancer.
  value = [
    "d7a8dd3b-7f95-4f9f-9ea6-fa28e4b5282b",
    "b9eb1c2d-236c-40e7-bcd6-5511de3ae6da"
  ]
}

output "user_cidr_blocks" {
  # Cidr blocks that should be whitelisted for the outside world, on the LB.
  # Should contain maps consisting of cidr_block and description keys.
  value = [{
    cidr_block = "0.0.0.0/0",
    description = "The known universe"
  }]
}

output "sysops_cidr_blocks" {
  # Cidr blocks that should be whitelisted for sysops activities, on ECS/RDS.
  # Should contain maps consisting of cidr_block and description keys.
  value = [{
    cidr_block = "213.154.235.68/32"
    description = "Lukkien LAN"
  }]
}

output "use_ecs_and_ec2" {
  value = "true"
}

output "use_shared_vpc_and_alb" {
  value = "true"
}

output "use_shared_rds" {
  value = "true"
}

output "logzio_token" {
    value = "MgEZxnQjJvTLRdKLYQUITPfAeKGyJBCA"
}
