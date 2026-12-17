output "customer" {
  # Name of the customer.
  # Must be URL-friendly, as it is used as part of the domain name.
  # Also used as AWS profile (make sure you've got that profile in ~/.aws/credentials)
  value = "go-tan"
}

output "region" {
  # The region used for your resources. Changing this will also need a change in files/backend.conf.
  value = "eu-west-1"
}

output "project" {
  value = "website"
}

# This is either 8 or 16
output "rds_password_length" {
  value = 16
}

output "lifecycle_policy_days" {
  value = 30
}

# Name that's being used if there's a shared environment
output "shared_name" {
  value = "shared"
}

# Only fill in value(s) if there's a shared meta-environment for the database instance
# Otherwise, leave the list empty
output "shared_env" {
  value = ["tst", "acc", "prd"]
}

# Only fill in value(s) if there's no shared meta-environment for the database instance
# Otherwise, leave the list empty
output "private_env" {
  value = []
}

# Only fill in value(s) if there are database instances with custom names
# This must be an object of keys that are strings, and values that are lists of strings
# LEAVE SHARED_ENV AND PRIVATE_ENV EMPTY IF YOU USE THIS
output "custom_dbs" {
  value = {}
}

# Only fill in value(s) if there are database instances with custom names
# This must be an object of keys that are strings, and values that are lists of strings
# LEAVE SHARED_ENV AND PRIVATE_ENV EMPTY IF YOU USE THIS
output "custom_vpcs" {
  value = {}
}
