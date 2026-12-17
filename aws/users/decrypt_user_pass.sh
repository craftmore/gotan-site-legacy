#!/bin/bash

#requirements aws cli, jq and terraform
#place me in aws/users dir for terraform state pull to work

#usefull commands / info:

#https://makandracards.com/makandra-orga/37763-gpg-extract-private-key-and-import-on-different-machine

#gpg --list-secret-keys sysops@lukkien.com
#gpg --export-secret-keys 1A8543CC71BA10ECD0205FC5E51CFA7E5D5F4F8D > private.key
#gpg --import private.key

#Lastpass: gpg key terraform users


export GPG_TTY=$(tty)

NR_OF_USERS=$(terraform state pull | jq '.resources[] | select(.type == "aws_iam_user_login_profile") | .instances[].attributes.id' | wc -l)

COUNTER=0
while [ $COUNTER -lt $NR_OF_USERS ]; do
	#echo $COUNTER
	NAME=$(terraform state pull | jq -r --argjson COUNTER "$COUNTER" '.resources[] | select(.type == "aws_iam_user_login_profile") | .instances[$COUNTER].attributes.id')
	PASSWORD=$(terraform state pull | jq -r --argjson COUNTER "$COUNTER" '.resources[] | select(.type == "aws_iam_user_login_profile") | .instances[$COUNTER].attributes.encrypted_password' | xargs | base64 --decode | gpg --decrypt)
	let COUNTER=COUNTER+1
	echo $NAME $PASSWORD
done
