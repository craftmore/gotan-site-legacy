#
# Adds a database to an RDS instance using Terraform.
# This is entirely optional; Sysops can create databases using the PSQL CLI instead.
#
# If your db_instance.instance_class == "shared", no dedicated RDS will be made for this environment, 
# instead all Environment instances assume there is already an RDS instance called "[project]_shared".
# The code below can then be used to create a database for your environment, on that shared RDS instance.

# Note that the provider needs to connect to Postgres for anything to work. Only EC2 instances and
# IP addresses listed under config/sysops_cidr_blocks are allowed to reach the shared RDS.
# This provider will cause your plan/apply to fail if it can't connect, before you get the chance
# to add your (home?) IP to config/sysops_cidr_blocks.
# Comment the stuff below out, add your IP and then run:
#   'terraform apply -target [address of the security group rule(s)]' to interject your IP.
# That will prevent the database from being destroyed while having this commented out.
#
# Of course you can also use this to add additional databases to your dedicated RDS.
# It just talks to whatever RDS instance you are using for your environment, shared or dedicated.
#
# Probably good to talk to Tiemen if you haven't used this before.
#

provider "postgresql" {
  version = "0.1.2"
  alias = "shared"
  database = "postgres"
  connect_timeout = "15"
  sslmode = "require"
  host = "${module.environment.rds_address}"
  username = "${module.environment.rds_username}"
  password = "${module.environment.rds_password}"
}

#P lease note that once you used this resource, removing it will destroy your database!
resource "postgresql_database" "prd" {
  provider = "postgresql.shared"
  name = "${module.config.project}_prd"
}

#
# If you wish to do this manually, follow these instructions:
# - Roll out your environment e.g. tst as you normally would
# - Find the shared statefile in S3 and get the RDS endpoint, username ([project]_shared) and password
# - Go to the task definition of your environment and fetch the environment password (your application will be trying to log in with that)
#
# - Run the following commands:
#     psql -h [project]-shared.[rds_endpoint] -d [project]_shared -U [project]_shared   -> apply shared password
#     CREATE DATABASE [project]_[environment];
#     CREATE ROLE [project]_[environment] WITH CREATEDB LOGIN CREATEROLE PASSWORD ‘[pw_from_task_definition]’ VALID UNTIL ‘infinity’;
#     GRANT rds_superuser TO [project]_[environment];
#
