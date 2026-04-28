#!/bin/bash

VM_IP=$(terraform -chdir=infra output -raw vm_public_ip)
SQL_SERVER=$(terraform -chdir=infra output -raw sql_server_name)

cat <<EOF > ansible/inventory.ini
[flask]
flask-vm ansible_host=${VM_IP} ansible_user=azureuser
EOF

cat <<EOF > ansible/group_vars/all.yml
sql_server: ${SQL_SERVER}
sql_user: flaskadmin
sql_password: ${SQL_PASSWORD}
EOF