# Demo DevOps Tutorial

Una API simple de demostración para implementar procesos DevOps completos.

## 🚀 Características

- API REST con FastAPI
- Versionado semántico automático
- CI/CD con GitHub Actions
- Validación de commits y branches
- Changelog automático
- Containerización con Docker

## 📋 Convenciones

### Nombres de Ramas
```bash
✅ Válidos: 
feature/add-new-endpoint
bugfix/fix-validation-error

❌ Inválidos: 
my-feature
develop
```

### Commits
```bash
✅ Válidos:
feat: add user endpoint
fix: resolve validation error

❌ Inválidos: 
added new feature
fix stuff
```

## 🔄 Flujo de Trabajo

1. Crear branch: `feature/nombre-descriptivo`
2. Hacer commits convencionales
3. Crear Pull Request
4. Merge a main → Release automático

## 🏃‍♂️ Ejecutar Localmente

```bash
# Instalar dependencias
pip install -r app/requirements.txt

# Ejecutar aplicación
uvicorn app.main:app --reload

# Acceder a la API
open http://localhost:8000
```

## 🐳 Docker

```bash
# Build
docker build -t demo-devops-api .

# Run
docker run -p 8000:8000 demo-devops-api
```