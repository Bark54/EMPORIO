# Sistema EMPORIO

Sistema de gestión integral para empleados, pedidos y producción.

## Estructura del Proyecto

```
EMPORIO/
├── Backend/              # Proyecto Django con API REST
│   ├── apps/
│   │   ├── empleados/   # Gestión de empleados
│   │   ├── asistencia/  # Control de asistencia
│   │   ├── pedidos/     # Gestión de pedidos
│   │   ├── produccion/  # Control de producción
│   │   └── nomina/      # Gestión de nómina
│   ├── empleados_project/
│   ├── manage.py
│   └── requirements.txt
├── Frontend/            # Aplicación React
│   ├── src/
│   │   ├── pages/      # Páginas principales
│   │   ├── components/ # Componentes reutilizables
│   │   ├── services/   # Servicios API
│   │   └── context/    # Contextos React
│   └── package.json
└── README.md
```

## Requisitos Previos

- Python 3.8+
- Node.js 14+
- PostgreSQL 12+
- pip (gestor de paquetes de Python)
- npm o yarn

## Instalación y Configuración

### 1. Base de Datos PostgreSQL

```bash
# Crear la base de datos
psql -U postgres -f Backend/database.sql

# O manualmente:
psql -U postgres
CREATE DATABASE emporio_db;
\q
```

### 2. Backend (Django)

```bash
# Navegar a la carpeta Backend
cd Backend

# Crear entorno virtual (recomendado)
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Crear archivo .env (copiar de .env.example)
# Configurar las variables de entorno:
# SECRET_KEY=tu-secret-key
# DEBUG=True
# DB_NAME=emporio_db
# DB_USER=postgres
# DB_PASSWORD=tu-password
# DB_HOST=localhost
# DB_PORT=5432

# Ejecutar migraciones
python manage.py makemigrations
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Iniciar servidor
python manage.py runserver
```

El backend estará disponible en `http://localhost:8000`

### 3. Frontend (React)

```bash
# Navegar a la carpeta Frontend
cd Frontend

# Instalar dependencias
npm install

# Iniciar servidor de desarrollo
npm start
```

El frontend estará disponible en `http://localhost:3000`

## Configuración de Variables de Entorno

### Backend (.env)

```env
SECRET_KEY=tu-secret-key-aqui
DEBUG=True
DB_NAME=emporio_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

### Frontend (.env)

```env
REACT_APP_API_URL=http://localhost:8000
```

## Características Principales

### Módulos Implementados

1. **Login y Autenticación**
   - Sistema de autenticación JWT
   - Protección de rutas privadas

2. **Panel de Control**
   - Dashboard con estadísticas generales
   - Resumen de empleados, pedidos y producción

3. **Gestión de Empleados**
   - CRUD completo de empleados
   - Gestión de departamentos y puestos
   - Búsqueda y filtrado

4. **Control de Asistencia**
   - Registro manual de entradas/salidas
   - Consulta de registros por fecha
   - Gestión de turnos
   - Justificaciones

5. **Nómina**
   - Períodos de nómina
   - Recibos de nómina
   - Conceptos de nómina (percepciones y deducciones)

6. **Gestión de Pedidos**
   - CRUD de pedidos
   - Gestión de clientes
   - Items de pedido
   - Control de estados

7. **Producción**
   - Órdenes de producción
   - Asignaciones de empleados
   - Registros de producción

## Endpoints API Principales

### Autenticación
- `POST /api/auth/login/` - Iniciar sesión
- `POST /api/auth/refresh/` - Refrescar token

### Empleados
- `GET /api/empleados/` - Listar empleados
- `POST /api/empleados/` - Crear empleado
- `GET /api/empleados/{id}/` - Detalle de empleado
- `PUT /api/empleados/{id}/` - Actualizar empleado
- `DELETE /api/empleados/{id}/` - Eliminar empleado
- `GET /api/empleados/departamentos/` - Listar departamentos
- `GET /api/empleados/puestos/` - Listar puestos

### Asistencia
- `GET /api/asistencia/registros/` - Listar registros
- `POST /api/asistencia/registros/registrar_entrada/` - Registrar entrada
- `POST /api/asistencia/registros/registrar_salida/` - Registrar salida
- `GET /api/asistencia/turnos/` - Listar turnos

### Pedidos
- `GET /api/pedidos/` - Listar pedidos
- `POST /api/pedidos/` - Crear pedido
- `POST /api/pedidos/{id}/cambiar_estado/` - Cambiar estado
- `GET /api/pedidos/clientes/` - Listar clientes

### Producción
- `GET /api/produccion/ordenes/` - Listar órdenes
- `POST /api/produccion/ordenes/` - Crear orden
- `POST /api/produccion/ordenes/{id}/cambiar_estado/` - Cambiar estado

### Nómina
- `GET /api/nomina/periodos/` - Listar períodos
- `GET /api/nomina/recibos/` - Listar recibos

## Uso

1. Inicia el servidor de backend Django
2. Inicia el servidor de frontend React
3. Accede a `http://localhost:3000`
4. Inicia sesión con las credenciales del superusuario creado

## Desarrollo

### Estructura de Carpetas

El proyecto está organizado por módulos:

- **Backend/apps/**: Contiene todas las aplicaciones Django
- **Frontend/src/pages/**: Contiene las páginas principales
- **Frontend/src/components/**: Componentes reutilizables
- **Frontend/src/services/**: Servicios para comunicación con API

## Notas

- Asegúrate de tener PostgreSQL instalado y corriendo
- El backend usa JWT para autenticación
- Todas las rutas del frontend están protegidas excepto `/login`
- Los modelos incluyen campos de auditoría (created_at, updated_at)

## Licencia

Este proyecto es de uso interno.

