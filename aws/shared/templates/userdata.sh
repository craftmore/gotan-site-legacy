#!/bin/bash
echo 'ECS_CLUSTER=${CLUSTER_NAME}' >> /etc/ecs/ecs.config

${CLOUDWATCH_MEMORY_MONITORING}

cat <<EOF > /etc/logrotate.d/docker-container
/var/lib/docker/containers/*/*.log {
  rotate 7
  daily
  compress
  missingok
  delaycompress
  copytruncate
}
EOF
