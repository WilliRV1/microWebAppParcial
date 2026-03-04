# 📤 Cómo compartir el proyecto en GitHub

## Opción 1: Crear un repositorio NUEVO en GitHub (Recomendado)

### Paso 1: Crear repo en GitHub
1. Ve a https://github.com/new
2. Llena:
   - **Repository name**: `microWebAppParcial`
   - **Description**: `Micro Proyecto 1: Microservicios con Docker Compose y Consul`
   - **Public** (para que tu compañero pueda verlo)
3. Click **Create repository**
4. **NO** inicialices con README (ya lo tenemos)

### Paso 2: Cambiar el origen remoto

En tu máquina local:

```bash
cd "/c/Users/delfo/Downloads/compu nube/microWebAppParcial"

# Cambiar origen remoto a tu nuevo repo
git remote set-url origin https://github.com/TU_USUARIO/microWebAppParcial.git

# Hacer push
git branch -M main
git push -u origin main
```

**Reemplaza `TU_USUARIO` con tu usuario de GitHub.**

### Paso 3: Compartir con tu compañero

Envía el link:
```
https://github.com/TU_USUARIO/microWebAppParcial
```

---

## Opción 2: Hacer Fork del repositorio original

Si quieres una variante del repo original:

1. Ve a https://github.com/omondragon/microWebAppParcial
2. Click **Fork** (esquina superior derecha)
3. GitHub crea `TU_USUARIO/microWebAppParcial` automáticamente

---

## Tu compañero: Cómo usar el repo

### 1. Clonar
```bash
git clone https://github.com/TU_USUARIO/microWebAppParcial.git
cd microWebAppParcial
```

### 2. Levantar
```bash
vagrant up
```

### 3. ¡Listo!
Acceder a `http://192.168.80.3:5001`

---

## Si necesitas actualizar desde tu máquina

```bash
# Hacer cambios
# ...

# Verificar cambios
git status

# Agregar cambios
git add .

# Commit
git commit -m "Descripción del cambio"

# Push a GitHub
git push origin main
```

Tu compañero puede entonces:
```bash
git pull origin main
```

Para obtener los cambios más recientes.

---

**¡Listo! Ahora tu compañero puede sustentar también.** 🎉
