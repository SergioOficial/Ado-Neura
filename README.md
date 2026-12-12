# 𐔌 Ado-Neura · Ado IA

**Ado IA** es la aplicación Android de **Ado-Neura**, un proyecto independiente para crear, entrenar y ampliar una IA propia.

[![Descargar Ado IA](https://img.shields.io/badge/Descargar-APK%20directa-8b5cf6?style=for-the-badge&logo=android)](https://github.com/SergioOficial/Ado-Neura/releases/download/latest/Ado-IA.apk)

La descarga entrega directamente el archivo **Ado-IA.apk**. La aplicación conserva el mismo identificador y la misma clave de firma para permitir actualizaciones.

## Actualizaciones automáticas

- Ado IA comprueba al abrirse si existe una versión nueva en GitHub Releases.
- Si encuentra una actualización, muestra un aviso dentro de la aplicación.
- El botón **Actualizar Ado IA** descarga Ado-IA.apk y abre el instalador de Android.
- Android puede pedir permiso para instalar aplicaciones de esta fuente. La instalación final siempre requiere confirmación del usuario.
- Cada compilación incrementa automáticamente versionCode y actualiza el archivo APK de la publicación latest.

## Estado

Ado-Neura está en desarrollo experimental. La APK es el cliente Android y necesita una API desplegada con el modelo entrenado para conversar; los pesos del modelo no están incluidos en el instalador.

## Entrenamiento

El modelo inicial se entrena desde pesos aleatorios con el corpus en español de data/train.txt. El entrenamiento y las pruebas se ejecutan mediante GitHub Actions. El modelo generado se guarda como artefacto de la ejecución.

## Estructura

- data/: corpus de entrenamiento.
- training/: entrenamiento del modelo.
- model/: configuración y salida local del modelo.
- inference/: generación de respuestas.
- api/: API HTTP.
- android/: aplicación Android Ado IA.
- tests/: pruebas automáticas.

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta [LICENSE](LICENSE) para ver los términos completos.
