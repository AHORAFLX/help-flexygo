# Panel de control <span class="fh-version-tag" title="Disponible desde la versión 10">10.0+</span>

En skin2026 el panel de control es una sola pantalla con todo lo que un administrador necesita para mantener la aplicación: en qué origen trabaja, cuánto hay de cada cosa, las herramientas de configuración por áreas, las acciones de mantenimiento y lo último que ha tocado.

<figure markdown="span">
  ![El panel de control en skin2026](../../docs_assets/images/ControlPanel/panel.png)
  <figcaption>El panel de control: estado y atajos arriba, acciones, áreas con sus herramientas y, a la derecha, el trabajo reciente</figcaption>
</figure>

---

## 1. Dónde está

En el carril de la izquierda, bajo **Administración** → **Panel de control**. La entrada se ve con el **modo desarrollo** encendido (**Modo Desarrollo**, en el mismo carril).

---

## 2. Qué se ve

### Estado

- **Origen activo**: el origen en el que se está trabajando (lo que se crea nace con él, y es lo que exportan *Generar scripts* y *Exportar como proyecto*).
- **Licencia** → **Ver el estado**: abre el estado de la licencia.

### Atajos

Una fila de accesos directos a las listas más usadas, cada uno con su cifra:

| Atajo | Cifra |
|---|---|
| **Objetos** (con **+** para crear uno con el asistente), **Páginas**, **Módulos**, **Procesos** | Los del origen activo / el total. `555/578` en Módulos: 555 son del origen activo de 578 que hay |
| **Plantilla sin lista** | Objetos del origen activo que no tienen plantilla de lista / objetos del origen activo |
| **Usuarios**, **Roles**, **Plantillas**, **App offline** | Cuántos hay |
| **Agentes de IA** | Sin cifra: lleva a los agentes de IA configurados |
| **WebAPI** | **on** (en verde) si la WebAPI de la instalación está encendida, **off** (neutro) si no. Lleva a su configuración |

### Acciones

<figure markdown="span">
  ![Las acciones del panel de control](../../docs_assets/images/ControlPanel/acciones.png)
  <figcaption>Las acciones de mantenimiento</figcaption>
</figure>

| Acción | Qué hace |
|---|---|
| **Recargar caché** | Vuelve a leer la configuración del sistema |
| **Convertir en base de desarrollo** | Convierte la base en una de desarrollo: borra la licencia y bloquea usuarios. Lleva el triángulo de aviso |
| **Vista previa** | Enseña la página como la vería un teléfono o una tableta, y la gira |
| **Minificar JS/CSS** | Interruptor: sirve los ficheros comprimidos |
| **Diagnóstico** | Comprobación del entorno |
| **Cambios en las tablas** | Qué ha cambiado en el modelo de datos |
| **Generar scripts** | Los guiones `MERGE` del origen activo |
| **Exportar como proyecto** | Convierte la aplicación en un proyecto de la plantilla de producto ([Exportar la aplicación como proyecto](../../2ProductDevelopment/8ExportProject/2Reference.md)) |
| **Traducir** | Traduce los textos de la base a otro idioma |

!!! note "El signo de dólar en los guiones"
    Después de actualizar Flexygo, la primera vez que se generan de nuevo los guiones de un proyecto, el signo de dólar (`$`) aparece en los guiones de datos como `\u0024`. Es normal: el valor guardado es el mismo, y los guiones generados antes siguen funcionando.

### Áreas

A la izquierda, las áreas de configuración —**Páginas y módulos**, **Objetos**, **Seguridad**, **Lógica y reglas**, **Informes**, **Entorno**, **Otras herramientas**, **aplicación sin conexión**, **Conectores**—, cada una con el número de herramientas que tiene. El número cuenta **lo que el usuario puede ver**: con otra seguridad, otro número. Al elegir un área, a su derecha salen sus herramientas; en **Entorno** está, por ejemplo, el [panel de salud](HealthPanel.md). Desde **Entorno → Configuración de la aplicación**, los administradores pueden [consultar y cambiar los ajustes del Backend y del Frontend](AppSettings.md).

### Tu trabajo reciente (*Your recent work*)

A la derecha, los últimos registros que ha tocado el propio usuario: cuál, de qué tipo (usuario, vista, página…), qué hizo (alta, cambio, baja, proceso) y cuándo.

### Cambios del diseñador <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #live-101 }

Revisa el origen activo antes de generar los scripts. El panel separa los elementos del origen actual de los objetos y colecciones del proyecto. **Generar scripts** abre el mismo formulario desde el panel y desde el acceso rápido. Al crear un objeto, completa la descripción con texto legible. Si quedan marcadores de campos sin sustituir, el asistente y la ficha impiden guardar.

En **Development**, si quieres ver en la siguiente petición los cambios del diseñador o de SQL, incluidos procedimientos, activa esta opción en la configuración de desarrollo del backend.

```json
{
  "FlexygoDev": {
    "LiveConfig": { "Enabled": true }
  }
}
```

Está desactivada de forma predeterminada. También puedes usar `FlexygoDev__LiveConfig__Enabled=true`. `FlexygoDev:LiveConfig:Tables` sustituye la lista de tablas de configuración observadas. Guardar datos no vacía la caché y en los demás entornos se conserva el comportamiento habitual.

## 3. Crear una tabla en una base de datos nueva <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

1. En **Atajos**, pulsa **+** junto a **Objetos**. En **Identidad**, indica los nombres y títulos del registro y de la colección.
2. En **Origen**, elige **Una tabla nueva** y selecciona la **Conexión**. En SQL Server, **Esquema** empieza en `dbo`. Puedes elegir otro esquema de esa base aunque todavía no tenga tablas. Si cambias de conexión, revisa el esquema de nuevo.
3. Rellena **Nombre de la tabla nueva** y **Campos clave**. Por ejemplo, para crear `dbo.Warehouses`, deja `dbo` en **Esquema**, escribe `Warehouses` como nombre y añade `WarehouseId` como clave.
4. Pulsa **Continuar**. Comprueba los datos en **Revisión** y pulsa **Crear objeto**.

## 4. Cambiar la lista desde el objeto <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

En skin2026, abre **Objetos** en el panel de control, busca el objeto y ábrelo. En el banco de trabajo, entra en **Estructura → Colección**. Puedes cambiar el título y el icono de la lista, el tamaño de página predeterminado, el filtro y el orden. Guarda los cambios y abre la lista para comprobarlos.

Si el objeto no tiene colección, la sección lo indica. En los objetos sin conexión, esta sección no aparece.
