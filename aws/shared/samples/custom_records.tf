#
# If you wish to add custom records to your Route53-managed hosted zones,
# we got your back.
#
# Just copy/paste to main.tf and modify to taste.
#

locals {
  prd_domain = "domain.com"
}

module "domain_com_A" {
  source = "../modules/route53/record"

  domain = "${local.prd_domain}"
  type = "A"
  records = ["213.154.250.250"]
}

module "domain_com_MX" {
  source = "../modules/route53/record"

  domain = "${local.prd_domain}"
  type = "MX"
  records = [
    "10 mx1.hc189626.iphmx.com.",
    "10 mx2.hc189626.iphmx.com."
    ]
}
