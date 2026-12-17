#
# If you wish to run custom ECS services, the sample below will allow you to do so. 
# The exact same setup is used by the Environment module internally, so all you need to do is take
# the correct variables from the Environment instance and build your own replacement or additional service.
#
# Designed to be placed in main.tf, but can be customised of course.
#
# Main.tf's ecs_cluster definition contains the var create_default_service, which you can set to false
# if you don't want the Environment to provision a default cluster for you.
#
# You can build your own Auto Scaling Group as well (not provided by this module), 
# to use different/additional instances for your cluster.
#
# The following will be provisioned for you:
# - An ECS Service, supporting ALB's load balancing on the given application port
# - A Target Group
# - An Attachment that links the given ASG to the Target Group
# - HTTP and HTTPS listeners which connect the ALB to the Target Group
# 
# You will need to provision:
# - A Container Definitions template (this sample assumes the Django-friendly template similar to the default in the Shared part)
# - A Task Definition resource
# - An ECR repository containing your application image, as you should use one image (with multiple versions) per registry.
#   Note that you can add registries in the main config in the Shared part.
#   Following this example, you should add a registry called "my-app".
#
# Enjoy customisability.
#

locals {
  service_name = "my-app"
  service_port = 81
}

data "aws_caller_identity" "current" {}
data "aws_region" "current" {}

data "template_file" "container_definitions" {
  template = "${file("${path.cwd}/../../../shared/templates/container_definitions_${local.service_name}.json")}"

  vars {
    # Customise as you wish. Depends on your Container Definitions template.
    APPLICATION_CONFIGURATION = "Acceptance"
    APPLICATION_SECRET_KEY = "${md5(module.config.project)}"
    PROJECT = "${module.config.project}"
    SERVICE = "${local.service_name}"
    DATABASE_URL = "postgres://${module.environment.rds_username}:${module.environment.rds_password}@${module.environment.rds_address}/${local.service_name}"
    IMAGE_URL = "${data.aws_caller_identity.current.account_id}.dkr.ecr.${data.aws_region.current.name}.amazonaws.com/${module.config.project}-${local.service_name}"
    MEMORY = 920 
    CPU_UNITS = 460 
    WSGI_AUTH_CREDENTIALS = ""
    HOST_PORT = "${local.service_port}" # must be unique
  }
}

resource "aws_ecs_task_definition" "default" {
  family = "${module.config.project}-acc-${local.service_name}"
  container_definitions = "${data.template_file.container_definitions.rendered}"
}

module "service_additional" {
  source = "../../../modules/service"

  project = "${module.config.project}"
  environment = "acc"
  name = "${local.service_name}"

  port = "${local.service_port}"

  vpc_id = "${module.environment.vpc_id}"
  http_listener_id = "${module.environment.lb_http_listener_id}"
  https_listener_id = "${module.environment.lb_https_listener_id}"
  listener_rule_priority = 0 # Change this to play well with other services / environments on the ALB!

  domains = ["${module.config.customer}-${module.config.project}.lukkien.com"]
  subdomains = ["${local.service_name}-acc"]
  # condition_paths = ["/*"] # Use this as well if you want to route based on path instead of on a custom subdomain. Mind the listener rule priorities!

  autoscaling_group_id = "${module.environment.autoscaling_group_id}"
  ecs_cluster = "${module.environment.ecs_cluster_id}"
  ecs_iam_role = "${module.environment.ecs_role_id}"
  task_definition_id = "${aws_ecs_task_definition.default.arn}"

  deployment_maximum_percent = 100
  deployment_minimum_healthy_percent = 0
}
