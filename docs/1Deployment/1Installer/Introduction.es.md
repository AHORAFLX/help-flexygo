# Instalador de Flexygo

El instalador de Flexygo es la herramienta principal para gestionar el ciclo de vida completo de una instalación: desde el despliegue inicial hasta la migración desde versiones anteriores o la desinstalación.

<figure markdown="span">
  ![Pantalla principal del instalador, con el menú a la izquierda](../../docs_assets/images/CoreDeployment/installer/home-es.png)
  <figcaption>La pantalla principal, con <b>Despliegue</b> abierto</figcaption>
</figure>

Primero se elige [el producto](Deployment.md#1-seleccion-de-producto) y después lo que quieres hacer con él. El sol o la luna de arriba cambian entre modo claro y oscuro.

## Modos disponibles

El instalador cubre los siguientes escenarios:

- **[Despliegue](Deployment.md)** — Instalación en un entorno de producción o pre-producción. Disponible en tres variantes: IIS básico (sitio único compartido), IIS avanzado (sitios independientes por componente) y Docker, en este equipo o en otro servidor.

- **[Desarrollo](Development.md)** — Instalación orientada a entornos locales de desarrollo, con opciones específicas para trabajar con el código fuente.

- **[Migración](Migration.md)** — Migración de proyectos o aplicaciones existentes de .NET Framework a Flexygo (.NET moderno).

- **[Preparar equipo](PrepareEnvironment.md)** — Revisión del equipo antes de desarrollar o desplegar: qué programas y herramientas faltan o tienen versión nueva, y su instalación desde la misma pantalla.

- **[Desinstalar](Uninstall.md)** — Eliminación limpia de una instalación existente, incluyendo los sitios de IIS y la base de datos de configuración.
