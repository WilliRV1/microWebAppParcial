# 🏪 Mini Store - Micro Proyecto 1: Computación en la Nube

**Universidad Autónoma de Occidente**
**Parcial: Cloud Computing**
**Fecha: Marzo 4, 2026**

---

## 📋 Descripción

Sistema de e-commerce basado en **microservicios** con:
- **3 microservicios Flask**: Users, Products, Orders
- **Docker Compose**: Orquestación de contenedores
- **Consul**: Service Discovery para descubrimiento dinámico
- **Vagrant**: Provisioning automático de VM

**Puntuación: 5.0 pts**
- Parte 1: microProducts + microOrders → 2.0 pts
- Parte 2: Docker Compose → 2.0 pts
- Parte 3: Consul Service Discovery → 1.0 pt

---

## 🚀 Requisitos previos

Instala en tu máquina:
1. **Vagrant**: https://www.vagrantup.com/downloads
2. **VirtualBox**: https://www.virtualbox.org/wiki/Downloads

---

## ⚡ Quick Start

### 1. Clonar el repositorio
```bash
git clone <URL-DEL-REPO>
cd microWebAppParcial
```

### 2. Levantar la VM
```bash
vagrant up
```

**Espera 3-5 minutos**

### 3. Acceder

| Servicio | URL |
|---|---|
| Frontend | `http://192.168.80.3:5001` |
| microUsers | `http://192.168.80.3:5002` |
| microProducts | `http://192.168.80.3:5003` |
| microOrders | `http://192.168.80.3:5004` |
| Consul UI | `http://192.168.80.3:8500` |

**Credenciales:** juan / 123

---

## 📁 Estructura

```
microWebAppParcial/
├── Vagrantfile          ← VM definition
├── script.sh            ← Docker installation
├── docker-compose.yml   ← 8 containers
├── init_*.sql           ← Database seeds
├── frontend/            ← Web app (Flask)
├── microUsers/          ← User service
├── microProducts/       ← Product service (CRUD)
├── microOrders/         ← Order orchestration ⭐
└── README.md
```

---

## 🔍 Cómo funciona

**microOrders** (el orquestador):
1. Recibe petición de crear orden
2. Verifica stock en microProducts: `GET /api/products/:id`
3. Actualiza inventario: `PUT /api/products/:id`
4. Guarda orden en su propia BD
5. Retorna confirmación

**Consul Service Discovery:**
- microOrders descubre microProducts dinámicamente
- No hardcodes URLs

---

## 🧪 Probar

### Navegador
1. `http://192.168.80.3:5001`
2. Login: juan/123
3. Products Management → Create order

### CLI
```bash
vagrant ssh servidorWeb

# Ver servicios en Consul
curl http://localhost:8500/v1/catalog/services

# Crear orden
curl -X POST http://localhost:5004/api/orders \
  -H "Content-Type: application/json" \
  -d '{"user":{"name":"juan","email":"juan@gmail.com"},"products":[{"id":1,"quantity":2}]}'
```

---

## 🔧 Comandos

```bash
# Conectarse a VM
vagrant ssh servidorWeb

# Ver contenedores
docker compose -f /home/vagrant/microWebAppParcial/docker-compose.yml ps

# Ver logs
docker compose -f /home/vagrant/microWebAppParcial/docker-compose.yml logs microusers

# Destruir VM
vagrant destroy
```

---

## 📚 Para la sustentación

1. Mostrar **Vagrantfile** → VM automation
2. Mostrar **docker-compose.yml** → Container orchestration
3. Mostrar **microOrders/orders/controllers/order_controller.py** → Lógica
4. Mostrar **Consul** → Service discovery
5. **Demo en vivo**: `vagrant up` → Login → Order → Consul UI

---

## ✅ Características

- ✅ Microservicios (3): Users, Products, Orders
- ✅ Docker Compose (8 contenedores)
- ✅ 3 DBs separadas (persistencia desacoplada)
- ✅ Consul service discovery (dinámico)
- ✅ Vagrant (reproducible)
- ✅ REST API
- ✅ Web frontend
- ✅ Health checks

---

**Educativo - UAO 2026**
