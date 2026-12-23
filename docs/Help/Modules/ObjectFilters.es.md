# Filtros de Objetos

Los filtros de búsqueda son una herramienta que nos ayuda a encontrar información de forma eficiente. Son instrumentos cuyo objetivo es reducir el efecto negativo causado por el exceso de información en las bases de datos, minimizar la información innecesaria o redundante y aumentar el nivel de especificidad o sensibilidad de la búsqueda lo máximo posible.  
Por defecto, cuando instalas **flexygo**, cada uno de los objetos existentes tiene dos tipos de filtro: un filtro de tipo **propiedades** y un filtro de tipo **texto**. También es posible crear tantos filtros nuevos como queramos para cualquier tipo de objeto.

## Crear el filtro en el asistente de objetos <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #wizard-101 }

En el asistente del objeto, abre la configuración del filtro y selecciona las propiedades por las que quieres buscar. Por ejemplo, añade **Estado** y **Fecha** a un filtro de pedidos. Revisa las propiedades incluidas y pulsa **Guardar** en el propio filtro. Para quitar una definición existente, usa **Eliminar**.

Prueba el filtro con un pedido que no esté en la primera página. En la skin 2026, escribir en el cuadro de la lista filtra solo las filas cargadas. Si hay más páginas, usa el enlace del aviso para abrir los filtros y buscar en todos los resultados. Puedes buscar valores con comillas, tildes o llaves.

## Cómo configurar un filtro de búsqueda

Para crear un nuevo filtro de búsqueda, debes acceder a la colección de la lista de resultados. Una vez allí, en la parte superior de la lista encontrarás varios iconos. El último icono proporciona la **gestión de filtros**.  
Para generar un nuevo filtro correctamente, el primer paso es asignar un nombre, el segundo seleccionar el tipo de búsqueda (propiedades o texto) desde el menú desplegable y finalmente indicar las propiedades que queremos usar como opciones de búsqueda.

Aquí tienes un ejemplo de creación de un filtro en modo propiedades.

![](../../docs_assets/images/Filters/newFilter_1.JPG "Imagen 1. Nueva búsqueda (1/2)")

![](../../docs_assets/images/Filters/newFilter_2.JPG "Imagen 2. Nueva búsqueda (2/2)")

## Modificación de búsquedas

También es posible modificar el nombre de la búsqueda, añadir o eliminar propiedades. Para ello, al hacer clic en el icono de filtros y después en "settings", accederemos a la correspondiente ventana de gestión de filtros.  
Es importante indicar en el primer desplegable la búsqueda que deseas editar. Desde esta pantalla el usuario puede generar nuevas búsquedas, modificar nombres, añadir propiedades y eliminarlas.

![](../../docs_assets/images/Filters/editFilter.jpg "Imagen 3. Gestión de filtros")

## Filtros por propiedades

En las siguientes capturas puedes ver el número de registros devueltos por la búsqueda. Primero, se puede observar (Imagen 4) el uso del apellido como propiedad de búsqueda y los resultados obtenidos.  
En la siguiente captura (Imagen 5), se incluyen las propiedades “Apellido” y “Nombre”, lo que provoca un cambio en el número de resultados devueltos. Finalmente, cabe indicar que los filtros de búsqueda pueden realizarse con múltiples propiedades simultáneamente.

![](../../docs_assets/images/Filters/editFilter.jpg "Imagen 4. Resultados de búsqueda por propiedad")

![](../../docs_assets/images/Filters/propertyFilters_2.JPG "Imagen 5. Resultados de búsqueda con dos propiedades a la vez")

## Filtros de texto

El filtro de **texto** funciona del mismo modo, solo que disponemos únicamente de un cuadro de texto que mostrará los campos sobre los que se realizará la búsqueda utilizando una condición *like*, todos al mismo tiempo.  
En la siguiente imagen (Imagen 7) puedes ver que, a partir del texto escrito, intentará encontrar coincidencias *like* en todas las columnas indicadas para la búsqueda.

![](../../docs_assets/images/Filters/textFilters.jpg "Imagen 6. Cómo se muestran los filtros de texto")

![](../../docs_assets/images/Filters/textFilters_2.jpg "Imagen 7. Resultados de búsqueda tipo texto")

Para más información, mira el siguiente vídeo.

<div class="video-wrapper">
    <iframe src="https://www.youtube.com/embed/Ddc1FJ4_iFE" title="Reproductor de video de YouTube" frameborder="0" allow="accelerómetro; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen=""></iframe>
</div>
