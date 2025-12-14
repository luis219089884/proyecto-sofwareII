# Sistema de Planificación Académica - UAGRM

Sistema de gestión académica para postgrado desarrollado con Django + GraphQL en el backend y React + TypeScript en el frontend.

## 🚀 Tecnologías

### Backend
- Python 3.x
- Django 5.2
- Graphene (GraphQL)
- PostgreSQL
- JWT Authentication

### Frontend
- React 18.3
- TypeScript
- Vite
- Apollo Client
- CSS Modules
- Lucide React (iconos)

## 📁 Estructura del Proyecto

```
modulos-sw2/
├── planificacion_backend/       # Backend Django + GraphQL
│   ├── config/                  # Configuración principal
│   ├── estudiante/              # Módulo de estudiantes
│   ├── docente/                 # Módulo de docentes
│   ├── maestria/                # Módulo de maestrías
│   ├── notas/                   # Módulo de notas
│   ├── horario/                 # Módulo de horarios
│   ├── modulosInscritos/        # Módulo de inscripciones
│   └── readmision/              # Módulo de readmisiones
│
└── planificacion_frontend-pablo/ # Frontend React
    ├── src/
    │   ├── modules/             # Módulos de negocio
    │   ├── components/          # Componentes reutilizables
    │   ├── api/                 # Queries y mutations GraphQL
    │   ├── pages/               # Páginas principales
    │   └── styles/              # Estilos CSS Modules
    └── public/
```

## ⚙️ Instalación y Configuración

### Backend

1. Navegar al directorio del backend:
```bash
cd planificacion_backend
```

2. Crear y activar entorno virtual:
```bash
python -m venv env
source env/Scripts/activate  # Windows
source env/bin/activate      # Linux/Mac
```

3. Instalar dependencias:
```bash
pip install django graphene-django django-graphql-jwt django-cors-headers psycopg2
```

4. Configurar base de datos PostgreSQL en `config/settings.py`

5. Ejecutar migraciones:
```bash
python manage.py migrate
```

6. Crear superusuario:
```bash
python manage.py createsuperuser
```

7. Iniciar servidor:
```bash
python manage.py runserver
```

El backend estará disponible en: `http://localhost:8000/graphql/`

### Frontend

1. Navegar al directorio del frontend:
```bash
cd planificacion_frontend-pablo
```

2. Instalar dependencias:
```bash
npm install
```

3. Iniciar servidor de desarrollo:
```bash
npm run dev
```

El frontend estará disponible en: `http://localhost:5173`

## 📊 Módulos Disponibles

- **Estudiantes**: Gestión de estudiantes de postgrado
- **Docentes**: Administración de docentes
- **Maestrías**: Catálogo de programas de maestría
- **Horarios**: Gestión de horarios de clases
- **Notas**: Registro y consulta de calificaciones
- **Módulos Inscritos**: Control de inscripciones a módulos
- **Readmisión**: Gestión de solicitudes de readmisión

## 🔐 Autenticación

El sistema utiliza JWT (JSON Web Tokens) para la autenticación. El token se almacena en localStorage y se envía en el header de cada petición GraphQL.

## 📝 Convenciones de Código

- **Backend**: Snake_case para Python, camelCase para GraphQL
- **Frontend**: camelCase para TypeScript/JavaScript
- **Componentes**: PascalCase para componentes React
- **Estilos**: CSS Modules con nomenclatura BEM

## 👥 Autor

Luis - UAGRM

## 📄 Licencia

Universidad Autónoma Gabriel René Moreno (UAGRM)
