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

#List of users per IAM group
output "admin_user_list" {
  value = [
	"t.broeder",
	"r.vanderstelt",
	#"p.akkermans",
	#"t.burton",
	#"t.glastra"
	]
}

output "external_user_list" {
  value = []
}

output "sales_and_management_user_list" {
  value = []
}


output "designer_user_list" {
  value = []
}

output "developer_user_list" {
  value = []
}

output "developer_power_user_list" {
  value = [
	"a.matin",
	"h.kamberovic",
	"m.westerhof",
	]
}

output "route53_admin_user_list" {
  value = []
}
