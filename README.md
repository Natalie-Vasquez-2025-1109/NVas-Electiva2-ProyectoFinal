# Práctica final DevOps: CI/CD con GitHub Actions

Aplicación web "¡Hola Mundo!" hecha con Python y Flask, con pruebas unitarias, imagen Docker y despliegue automático.

- Aplicación en producción: https://practica-final-devops-latest-dj92.onrender.com/

## Flujo automático

Cada push a `main` ejecuta `.github/workflows/ci-cd.yml`:

1. Instala las dependencias (`pip install -r requirements-dev.txt`).
2. Ejecuta las pruebas con `pytest`.
3. Construye la imagen y la sube a Docker Hub (`latest` y `sha-<commit>`).
4. Pide a Render que despliegue esa imagen.

## Ejecutar en local

```
pip install -r requirements-dev.txt
pytest
python -m flask --app app run
```

## Ejecutar con Docker

```
docker build -t practica-final-devops .
docker run --rm -p 8000:8000 practica-final-devops
```

Abrir http://localhost:8000. El estado de la aplicación está en `/health`.
