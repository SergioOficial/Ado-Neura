# IA-Porject · Ado IA

<p align="center">
  <img src="android/app/src/main/icon/ado-icon-preview.webp" alt="Icono de Ado IA" width="120">
</p>

**Ado IA** es la aplicación Android del proyecto IA-Porject. Su objetivo es desarrollar una IA propia, entrenada y ampliada progresivamente.

[![Descargar Ado IA](https://img.shields.io/badge/Descargar-APK%20directa-8b5cf6?style=for-the-badge&logo=android)](https://github.com/SergioOficial/IA-Porject/releases/download/latest/app-release.apk)

La descarga anterior entrega directamente el archivo APK más reciente. La aplicación conserva el mismo identificador y la misma clave de firma en las actualizaciones.

## Actualizaciones automáticas

- La APK comprueba al abrirse si existe una versión más nueva publicada en GitHub Releases.
- Si encuentra una actualización, muestra el aviso dentro de Ado IA.
- Al tocar **Actualizar Ado IA**, descarga la APK nueva y abre el instalador de Android.
- Android puede pedir permiso para instalar aplicaciones de esta fuente. Por seguridad, la instalación final siempre requiere confirmación del usuario.
- Las nuevas compilaciones incrementan automáticamente `versionCode` y reemplazan el APK de la publicación `latest`.

## Estado de la aplicación

Ado IA es todavía experimental. La APK es el cliente Android y necesita una API de IA desplegada y con el modelo entrenado para poder conversar. No incluye los pesos del modelo dentro del instalador.

## Entrenamiento

El modelo inicial se entrena desde pesos aleatorios con el corpus español de `data/train.txt`. El pipeline y las pruebas se ejecutan mediante GitHub Actions.

## Estructura

- `data/`: corpus de entrenamiento.
- `training/`: entrenamiento del modelo.
- `model/`: configuración y salida local del modelo.
- `inference/`: generación de respuestas.
- `api/`: API HTTP.
- `android/`: aplicación Android Ado IA.
- `tests/`: pruebas automáticas.

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta el archivo [LICENSE](LICENSE) para ver los términos completos.
