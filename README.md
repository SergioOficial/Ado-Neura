# IA-Porject

Proyecto de inteligencia artificial propia, independiente de servicios de modelos externos. El desarrollo comienza con un modelo de lenguaje pequeño entrenado desde pesos aleatorios sobre un corpus inicial en español. Se ampliará progresivamente con mejores datos, evaluación, memoria y herramientas.

## Etapas

1. Preparar y validar un corpus conversacional en español.
2. Entrenar un modelo GPT pequeño desde cero como primera prueba reproducible.
3. Evaluar generación y guardar el modelo como artefacto de GitHub Actions.
4. Exponer inferencia mediante una API propia.
5. Crear la aplicación Android (APK) para conversar con la IA.
6. Añadir memoria y almacenamiento Firebase de forma opcional.

## Entrenamiento

El primer modelo es una prueba técnica pequeña para comprobar el pipeline; no equivale a un asistente avanzado. El entrenamiento se ejecuta manualmente desde **Actions → Entrenar modelo inicial → Run workflow**. El resultado se publica como artefacto descargable de la ejecución. No se guardan pesos grandes en Git.

## Ejecución local

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python training/train.py --epochs 12
python inference/chat.py --prompt "Hola, ¿qué puedes hacer?"
```

## Estructura

- `data/`: corpus versionado y datos de ejemplo.
- `training/`: tokenizer, entrenamiento y evaluación.
- `model/`: configuración del modelo.
- `inference/`: generación de texto.
- `api/`: servicio HTTP para la futura APK.
- `android/`: aplicación Android.
- `tests/`: pruebas automáticas.

## Privacidad y seguridad

No subir claves, contraseñas, tokens ni datos personales al corpus. Antes de usar conversaciones reales para entrenar, deben anonimizarse y contar con autorización. Firebase no es necesario para el primer entrenamiento.

## Licencia

Proyecto en desarrollo. Añadir licencia antes de distribuirlo públicamente.
