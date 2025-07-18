#!/bin/bash
set -e

# Install Docker
sudo yum update -y
sudo yum install -y docker
sudo systemctl start docker
sudo systemctl enable docker

# Authenticate to ECR
aws ecr get-login-password --region ap-northeast-2 | sudo docker login --username AWS --password-stdin 057088884383.dkr.ecr.ap-northeast-2.amazonaws.com

# Pull Docker image
sudo docker pull 057088884383.dkr.ecr.ap-northeast-2.amazonaws.com/my-jupyter-image:latest

# Run container
sudo docker run -d -p 8888:8888 057088884383.dkr.ecr.ap-northeast-2.amazonaws.com/my-jupyter-image:latest