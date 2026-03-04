# -*- mode: ruby -*-
# vi: set ft=ruby :

Vagrant.configure("2") do |config|

  config.vm.define :servidorWeb do |servidorWeb|
    servidorWeb.vm.box = "bento/ubuntu-22.04"
    servidorWeb.vm.network :private_network, ip: "192.168.80.3"

    # Copiar todo el proyecto a la VM
    servidorWeb.vm.provision "file", source: "frontend", destination: "/home/vagrant/microWebAppParcial/frontend"
    servidorWeb.vm.provision "file", source: "microUsers", destination: "/home/vagrant/microWebAppParcial/microUsers"
    servidorWeb.vm.provision "file", source: "microProducts", destination: "/home/vagrant/microWebAppParcial/microProducts"
    servidorWeb.vm.provision "file", source: "microOrders", destination: "/home/vagrant/microWebAppParcial/microOrders"
    servidorWeb.vm.provision "file", source: "docker-compose.yml", destination: "/home/vagrant/microWebAppParcial/docker-compose.yml"
    servidorWeb.vm.provision "file", source: "init.sql", destination: "/home/vagrant/microWebAppParcial/init.sql"
    servidorWeb.vm.provision "file", source: "init_users.sql", destination: "/home/vagrant/microWebAppParcial/init_users.sql"
    servidorWeb.vm.provision "file", source: "init_products.sql", destination: "/home/vagrant/microWebAppParcial/init_products.sql"
    servidorWeb.vm.provision "file", source: "init_orders.sql", destination: "/home/vagrant/microWebAppParcial/init_orders.sql"

    servidorWeb.vm.provision "shell", path: "script.sh"
    servidorWeb.vm.hostname = "servidorWeb"

    servidorWeb.vm.provider "virtualbox" do |vb|
      vb.memory = "2048"
      vb.cpus = 2
    end
  end
end
