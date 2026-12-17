# 
# If SES (Simple Email Service) is the name of your game,
# this example's got your back.
#
# Just copy/paste to main.tf and modify to taste.
# All provided domains will be SES-enabled, automatically provisioning the following:
# - Domain identity verification 
# - Automatically added _amazonses TXT record on the given domain(s) for verification
# - Automatically added _domainkey CNAME records on the given domain(s), after verification; see note below.
#
# After verification is complete (takes time; you don't want to automate this), run an additional terraform apply
# because at that point, the domain verification resource will contain _domainkey information which we need to 
# add as Route53 records to the given domains. When doing an apply after verification is successful, this record
# information will be automatically detected and added as CNAME records to the given Hosted Zones (domains).
#

module "ses_domains" {
  source = "../modules/ses"
  domains = "${module.config.domains}"
}
