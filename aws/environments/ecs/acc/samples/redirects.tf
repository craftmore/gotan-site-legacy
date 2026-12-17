#
# Redirects. You know what they are.
# 
# Two flavours: HTTP and HTTPS redirects.
# - HTTP redirects couple a Route53 record to a new S3 bucket, which performs the redirect.
# - HTTPS redirects additionally provision CloudFront (S3 can't implement SSL) which sits between Route53 and S3.
# 
# You make a redirect HTTPS-capable by simply providing ssl_certificate, which then causes Cloudfront to be provisioned.
#
# By default, a hosted zone is created for your redirect domain, however, best practice is to redirect domain.com to www.domain.com.
# In this example, domain.com is your existing production domain, so you want to reuse this. Provide use_existing_hosted_zones = true
# in this case.
#
# Consider the location of this stuff; does it belong to Shared or to an Environment?
#

# HTTPS redirect from non-www to www.domain.com
module "redirect-to-www" {
  source = "../../../modules/redirect"

  ssl_certificate = "7b406003-d955-4d64-a629-24b21eb9f6d0" # Must contain your domain, must be placed in us-east-1 region as required by CloudFront
  use_existing_hosted_zones = true
  domains = ["domain.com"]
  target = "https://www.domain.com"
}

# HTTP redirect from two other domains to www.domain.com
module "redirect-other-domain-com" {
  source = "../../../modules/redirect"

  domains = [
    "other-domain.com",
    "www.other-domain.com",
  ]
  target = "https://www.domain.com"
}
