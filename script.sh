#!/bin/bash

echo "=== Instalando Docker ==="
sudo apt-get update
sudo apt-get install -y ca-certificates curl gnupg

# Agregar clave GPG de Docker
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
sudo chmod a+r /etc/apt/keyrings/docker.gpg

# Agregar repositorio de Docker
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# Agregar vagrant al grupo docker
sudo usermod -aG docker vagrant

echo "=== Docker instalado ==="
docker --version
docker compose version

echo "=== Levantando servicios con Docker Compose ==="
cd /home/vagrant/microWebAppParcial
sudo docker compose up -d --build

echo "=== Listo! Servicios corriendo ==="
echo "Frontend: http://192.168.80.3:5001"
echo "microUsers: http://192.168.80.3:5002"
echo "microProducts: http://192.168.80.3:5003"
echo "microOrders: http://192.168.80.3:5004"
echo "Consul UI: http://192.168.80.3:8500"
