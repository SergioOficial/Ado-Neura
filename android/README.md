# Aplicación Android Ado IA

La APK es el cliente Android de Ado-Neura. La dirección de la API se inyecta durante la compilación desde la variable de repositorio `ADO_NEURA_API_URL` de GitHub Actions; no se solicita al usuario dentro de la aplicación. El modelo debe estar desplegado en esa API y disponible en `model/output/`. Los pesos no se incluyen dentro de la APK.

Paquete Android: `com.sergiodev.iaporject`.

Para configurar la dirección: GitHub → Settings → Secrets and variables → Actions → Variables → New repository variable. Nombre: `ADO_NEURA_API_URL`. Valor: URL HTTPS pública de la API, sin barra final.
