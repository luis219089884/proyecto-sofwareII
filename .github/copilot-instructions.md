# Copilot Instructions - Sistema de Planificación Académica

## Arquitectura del Proyecto

Este es un sistema de gestión académica dividido en dos repositorios:

- **Backend**: Django + GraphQL (`planificacion_backend/`)
- **Frontend**: React + TypeScript + Vite (`planificacion_frontend-pablo/`)

### Backend: Django + Graphene

**Estructura modular por dominio**: Cada app Django representa un módulo académico (estudiante, docente, notas, maestria, etc.) con su propio `models.py`, `schema.py`, y `migrations/`.

**GraphQL centralizado**: Todas las queries y mutations se combinan en [`config/schema.py`](planificacion_backend/config/schema.py):
```python
# Cada app exporta Query y Mutation
from estudiante.schema import Query as EstudianteQuery, Mutation as EstudianteMutation
# Se combinan en una clase unificada
class Query(EstudianteQuery, DocenteQuery, ..., graphene.ObjectType): pass
```

**Patrón de Schema**: Cada [`{app}/schema.py`](planificacion_backend/estudiante/schema.py) define:
- `{Model}Type`: DjangoObjectType para exponer el modelo
- `Create{Model}`: Mutation para crear registros
- `Update{Model}`: Mutation para actualizar
- `Delete{Model}`: Mutation para eliminar
- `Query`: Queries con `all_{models}` y `{model}_by_id`

**Base de datos**: PostgreSQL configurada en [`settings.py`](planificacion_backend/config/settings.py):
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'portal_DB',
        'USER': 'postgres',
        'PASSWORD': '123',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

**Autenticación**: JWT con `graphql_jwt` - Token se incluye como header `JWT {token}`.

### Frontend: React + Apollo Client

**Organización por módulos**: [`src/modules/`](planificacion_frontend-pablo/src/modules/) contiene módulos de negocio (Postgrado, PEI, POA, Login, etc.), cada uno con su propia estructura de components/pages/types.

**GraphQL client**: Apollo Client configurado en [`src/lib/apolloClient.ts`](planificacion_frontend-pablo/src/lib/apolloClient.ts):
- Endpoint: `http://localhost:8000/graphql/`
- Auth: JWT token desde localStorage con header `authorization: JWT {token}`

**Patrón de queries/mutations centralizado**: 
- Queries en [`src/api/queries_graphql/{modulo}/use{Entity}Queries.ts`](planificacion_frontend-pablo/src/api/queries_graphql/postgrado/useEstudianteQueries.ts)
- Mutations en [`src/api/mutation_graphql/{modulo}/use{Entity}Mutations.ts`](planificacion_frontend-pablo/src/api/mutation_graphql/postgrado/useEstudianteMutations.ts)
- Exportan hooks personalizados: `useEstudiantes()`, `useCreateEstudiante()`, etc.

**Patrón de página CRUD estándar**: Ver [`NotasPage.tsx`](planificacion_frontend-pablo/src/modules/Postgrado/notas/pages/NotasPage.tsx):
1. Consume hooks de queries/mutations
2. Maneja estado local para modales y formularios
3. Usa `FloatingAlert` y `FloatingConfirm` para feedback
4. Llama `refetch()` después de mutaciones exitosas

**Componentes reutilizables**: 
- [`components/common/`](planificacion_frontend-pablo/src/components/common/): Button, Modal, etc.
- [`components/Alert/`](planificacion_frontend-pablo/src/components/Alert/): FloatingAlert, FloatingConfirm

## Comandos de Desarrollo

### Backend
```bash
cd planificacion_backend
python manage.py runserver              # Inicia servidor en :8000
python manage.py makemigrations         # Crear migraciones
python manage.py migrate                # Aplicar migraciones
python manage.py createsuperuser        # Crear admin
```

Acceso a GraphiQL: `http://localhost:8000/graphql/`

### Frontend
```bash
cd planificacion_frontend-pablo
npm run dev                             # Inicia Vite dev server en :5173
npm run build                           # Build producción
npm run lint                            # ESLint
```

## Convenciones Críticas

### Backend
- **Nombres de mutations**: Usar camelCase (`createEstudiante`, no `create_estudiante`)
- **Campos obligatorios**: Siempre incluir defaults en models.py para evitar migraciones complejas
- **CORS**: Configurado para permitir todos los orígenes en desarrollo (`CORS_ALLOW_ALL_ORIGINS = True`)

### Frontend
- **Tipos TypeScript**: Definir interfaces en `{module}/types/{entity}.ts` (ej: `Estudiante`, `Nota`)
- **Manejo de errores GraphQL**: Capturar tanto `error.graphQLErrors` como `error.networkError.result.errors`
- **IDs en mutations**: Convertir a string: `id: String(formData.id)`
- **Refetch después de mutations**: Siempre llamar `refetch()` para actualizar la UI

### Integración
- El frontend espera que todas las queries/mutations sigan el patrón del backend (camelCase, estructura `{mutation} { {entity} { fields } }`)
- Tipos de GraphQL se mapean 1:1 con interfaces TypeScript
- Estados comunes: "Activo", "Inactivo" (usar exactamente estos valores)

## Flujo de Agregar Nueva Entidad

1. **Backend**: Crear app Django con model, schema (Type + CRUD mutations)
2. **Backend**: Registrar en `config/schema.py` y `INSTALLED_APPS`
3. **Backend**: `makemigrations` y `migrate`
4. **Frontend**: Crear tipos en `modules/{Modulo}/{entity}/types/`
5. **Frontend**: Crear queries/mutations en `api/queries_graphql/` y `api/mutation_graphql/`
6. **Frontend**: Crear componentes y página siguiendo patrón de NotasPage

## Referencias Clave

- Ejemplo completo de CRUD: [`estudiante/`](planificacion_backend/estudiante/) (backend) + [`modules/Postgrado/estudiante/`](planificacion_frontend-pablo/src/modules/Postgrado/estudiante/) (frontend)
- Configuración GraphQL: [`config/schema.py`](planificacion_backend/config/schema.py) + [`lib/apolloClient.ts`](planificacion_frontend-pablo/src/lib/apolloClient.ts)
- Patrón de página: [`NotasPage.tsx`](planificacion_frontend-pablo/src/modules/Postgrado/notas/pages/NotasPage.tsx)
