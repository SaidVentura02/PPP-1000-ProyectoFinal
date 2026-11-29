
```
    @author ffloresh@unah.hn, iadiazr@unah.hn, said.ventura@unah.hn
    @version 0.1.4
    @date 2026/11/14
    @since 2026/11/28
``


# Documentación

# Introducción

A continuación se presentará un seguimiento y documentación de todos los componentes, propuestas y funcionalidades del proyecto asignado en la clase paradigmas de programación.

El proyecto se enfoca en un portal web de un servicio turistico con sede en Tegucigalpa. Mediante dicho portal se debe poder administrar y visualizar tanto información del sistemas como estadísticas. 

## Arquitectura del proyecto

Para el desarrollo del sistema se emplearán 4 lenguajes de programación, cada uno con un proposito dentro de cada capa del software. 

 - Javascript: Capa del frontend; Permitirá modelar la estructura visual del sistemas, así como modificar los elementos del DOM.
 - PHP: Capa del Backend; Se empleará para la lógica del manejo de las consultas del lado del Frontend.
 - Prolog: Empleado para almacenar la base de conocimientos del sistema. Los datos del sistema se almacenarán a traves de hechos.
 - Python: Se utilizará python para los cálculos de métricas y estadísticas. También se se hará uso de su capacidad de manejo de listas en el enfoque del paradigma funcional mediante List Comprehension.

## Base de conocimiento
Los principales actores de la base de conocimiento serán los turistas, los guias y los destinos turisticos.A partir de estos se desarrollaran todos los hechos y reglas que daran forma al esquema de la base de conocimientos, quienes van, quien los acompaña, a donde van, y en que horario.

Empezaremos definiendo el hecho turista, el cual tendra los argumentos de nombre, edad, DNI y nacionalidad, la cual llenamos manualmente con 25 turistas, de modo que haya suficientes datos para fromar los grupos.

Luego definimos dos reglas para grupos de turistas distintos, grupo_turista5 para grupos de maximo 5 turistas y grupo_turistas10 para geupos de maximo 10 turistas. En ambas se diferenciaran los turistas por su DNI (ya que puede haber nombre repetidos pero el DNI es unico), de modo que no haya turistas repetidos en distintos grupos.

Definimos el hecho transporte que tendra como parametros los tipos de transporte donde viajaran los grupos de turistas:
- *Camioneta.*
- *Bus pequeño.*

Despues definimos el tipo de destino que puede ser:
- *Cultural.*
- *De naturaleza/aire libre.*

Con esa logica definimos el hecho destinos que tendra de argumentos el nombre de el destino, el tiempo limite (que es una constante de 50 minutos por grupo en cada destino), tipo de destino antes definido, y creamoa manualmente tres destinos:
- *Parque Nacional El Picacho (naturaleza/aire libre).*
- *Basilica de Suyapa(cultural)*
- *Cerro Juana Lainez(naturaleza/aire libre).*

Continuamos con el hecho guia, que tendra de argumentos el id del guia, el grupo de turistas que tendra a su cargo y el transporte que utilizaran. Creamos manualmente 4 guias, de los cuales uno tendra un grupo de 10 turistas y viajaran en un bus pequeño y los otros tres tendran un grupo de 5 turistas transportandose en camionetas.

Seguimos definiendo el itinerario, en este sera creado de manera dinamica donde reune los 4 guias con sus respectivos grupos de turistas.Hacemos una regla que forme el grupo de 10 y los tres grupos de 5, y prueba que ningun turista se repita en cada grupo, osea, que no este con dos guias.

A continuacion definimos el hecho horario que tiene como argumentos al guia, el cual sera identificado por su id(y que ya esta enlazado con su grupo de turistas), la hora de entrada y la hora de salida. Creamos manualmente un horario para cada guia, de 50 minutos cada uno para cumplir con el tiempo limite. Estos horarios seran cada hora para evitar colisiones de grupos en un solo lugar.

Definimos tambien el hecho visita que recibe de argumentos el horario (enlazado con el guia y el grupo) y el destino que visitaran. Creamos manualmente una visita por cada horario creado anterioremente.

Seguimos definiendo el hecho ruta que contiene un horario por cada visita. Como tenemos 4 grupos y 4 guias, habra 4 visitas, y por lo tanto la ruta recibira como argumentos los horarios correspondientes.

Por ultimo, se incluye el hecho estacion, con los argumentos nombre y cada hora.

#### (Modificaciones)

El hecho **turista** ahora posee el argumento ***numero_grupo***, para poder organizar con mayor facilidad todos los registros de turistas en la base de conocimientos.

El hecho **guia** ahora solo posee los argumentos ***nombre*** y ***numero_grupo***.

Se decidio por modificar el hecho **destino**, ahora los argumentos solamente son el nombre del destino y el tipo.

La mayor modificación se encuentra al implementar el hecho **grupo**. En lugar de utilizar varios hechos para formar los grupos, se optó por emplear un solo hecho donde los argumentos son: ***nombre_grupo***, ***guia***, ***turista***, ***destino***, ***transporte***. Tambien se definen las reglas para con las cuales se podra realizar las consultas acerca de los guías y turistas asignados a cada grupo mediante el argumento ***numero_grupo***.

Se modifica el hecho **horario**, ahora sus argumentos son **guia** y tanto la hora de llegada y hora de salida en el destino, la cual se establece que es 50 minutos maximo por cada visita.

### Dialogs de estadísticas

En la columna de opciones se agregaron cuatro botones que abren un dialog con una estadística cada uno:
- **Ver Turistas por Frecuencia a Destino:** Muestra los 3 turistas que más veces han visitado cada destino.
- **Ver Turistas por Guia:** Muestra los turistas de cada guía.
- **Ver Destinos Relacionados:** Muestra, para cada destino, los otros destinos que visitaron los turistas que fueron a él.
- **Ver Destinos por Turista:** Muestra los destinos que visita cada turista.

El contenido de cada dialog se crea afuera de `createDialog`, igual que el de Autores, Ayuda y Acerca De. Es un `div` con un título (`h2`), un párrafo (`p`) y una tabla creada con `tableElement` y `addHeaders`. Luego se le pasa a `createDialog` y el botón de cerrar se agrega al dialog con `appendChild`.

Cada tabla se llena con una función flecha asíncrona (`requestFrequentTourist`, `requestTouristOfGuide`, `requestRelatedDestinations` y `requestTouristsDestinations`). Cada una pide los datos a su API con `getData`, convierte el campo `data` de la respuesta con `JSON.parse` y agrega una fila a la tabla por cada elemento con `map` y `addContent`. Si la respuesta no es exitosa, se muestra `ERROR` en la consola. Las funciones se ejecutan una sola vez, al cargar la página.

Las columnas de cada tabla son:
- **Frecuencia:** Destino, Turista, DNI y Visitas.
- **Turistas por guía:** Turista, DNI y Guia.
- **Destinos relacionados:** Destino y Destino relacionado.
- **Destinos por turista:** Turista, DNI y Destino.

Las APIs no reciben parámetros. Devuelven todos los resultados y la tabla los muestra completos.

#### (Modificaciones: itinerarios y rutas)

La base de conocimientos se amplió para poder armar itinerarios completos, donde cada grupo visita varios destinos en un mismo día sin coincidir con otro grupo en el mismo lugar.

Los cambios en los datos existentes son:
- Se agregó el tipo de destino ***Religioso***. Ahora los tipos son Cultural, Naturaleza y Religioso, y la Basilica de Suyapa pasó a ser de tipo Religioso.
- Se agregó el destino ***Antigua Casa Presidencial*** (Cultural). Ahora hay cuatro destinos: Parque Nacional El Picacho, Basilica de Suyapa, Cerro Juana Lainez y Antigua Casa Presidencial.
- Se agregó el transporte ***bus grande***, junto a camioneta y bus pequeño.
- Los cuatro guías son Juan (grupo_1), Guadalupe (grupo_2), Rodrigo (grupo_3) y Antonio (grupo_4). El grupo_2 tiene 10 turistas y los otros tres tienen 5, para un total de 25 turistas.

Dejaron de usarse los hechos y reglas *grupo_turista5*, *grupo_turista10*, *itinerario*, *visita*, *estacion* y la versión anterior de *ruta*, que recibía un horario por cada visita. Su función la cubren ahora los siguientes hechos y reglas:
- **franja(numero_franja, hora_llegada, hora_salida):** Define las cuatro franjas de horario del día, de 50 minutos cada una: 7:00 AM a 7:50 AM, 8:00 AM a 8:50 AM, 10:00 AM a 10:50 AM y 11:00 AM a 11:50 AM.
- **parada(numero_grupo, numero_franja, destino):** Indica en qué destino está cada grupo en cada franja. Hay 16 paradas, cuatro por grupo. Los grupos rotan por los cuatro destinos de manera que, en una misma franja, cada destino recibe un solo grupo. Como cada turista pertenece a un grupo, a través de él visita los cuatro destinos.
- **transporte_grupo(numero_grupo, transporte):** Asigna un transporte a cada grupo: grupo_1 y grupo_2 en bus pequeño, grupo_3 en bus grande y grupo_4 en camioneta.
- **choque(franja, destino, grupo1, grupo2):** Regla de validación. Dos grupos distintos chocan si están en el mismo destino en la misma franja. Con los datos actuales la regla no tiene ninguna respuesta, lo que comprueba que los itinerarios no se solapan.
- **ruta(grupo, guia, franja, destino, transporte, llegada, salida):** Regla que une la parada de un grupo con la hora de su franja, su guía y su transporte. Tiene 16 respuestas, que forman los 4 itinerarios completos, uno por grupo.

El hecho **horario** se mantiene con el horario de cada guía, pero los itinerarios se construyen con las franjas.

# JavaScript
La primera versión del proyecto incluye programas básicos de funcionamiento con el lenguaje de programación de JavaScript. Estos archivos conforman la base del FrontEnd del proyecto donde se cimentará la interfaz web con la que el usuario interactuará. 

La segunda versión del proyecto agrega componentes visuales importantes, uso de estilos y páginas. Define una mejora sustancial en el FrontEnd del proyecto.

JavaScript presenta las propiedades y utilidades perfectas para el desarrollo FrontEnd, por lo que es el lenguaje principal para la parte gráfica de la aplicación.

# Archivos HTML
## Inicio (index.html)

Documento HTML que forma la primera y principal SPA del proyecto. Se enfoca en brindar el punto de entrada para el interprete de la web para mostrar el proyecto. No contiene encabezado, contenido ni estilos escritos en HTML: solo carga main.js como módulo, y JavaScript crea el head y el resto de la página de manera dinámica. El tema actual (claro u oscuro) ya no se define en el HTML, sino en el archivo `.env`, y se obtiene por medio de la API env.

Muestra el panel principal de la aplicación en una columna, mostrando la información de turistas, guías y destinos. En una segunda columna, muestra las opciones del sistema.

Su estructura es la siguiente:
- **header**: Muestra el panel de navegación principal de toda la aplicación. Permite ir al inicio y a la página de rutas.
- **main:** Se divide en dos partes, **leftCol** que muestra la columna izquierda la cual es la principal, que guarda los listados de datos y **rightCol** que es la columna secundaria, la cual muestra opciones al usuario.
- **footer:** Muestra las opciones informativas del sistema como ser Autores, Ayuda y Acerca de.

## Rutas Turísticas (routes.html)

Documento HTML. Forma el punto de entrada para la segunda SPA del proyecto. Su función es mostrar las 4 rutas turísticas que soporta el sistema. 

Igual que Inicio, solo carga su archivo de JavaScript (routes.js) como módulo, y la página se crea de manera dinámica.

Su estructura es la siguiente:
- **header:** Misma funcionalidad del header de la página Inicio.
- **main:** Muestra el título de la página y la tabla con las rutas.
- **footer:** Misma funcionalidad del footer de la página de Inicio.

## main.js

Es el documento principal del FrontEnd de la página principal. Su función es escribir lo que será mostrado en el index.html. Agrega los elementos de la página de manera dinámica.

### Imports 
main.js importa los siguientes módulos:

- **dom.js:** Usa los métodos init para inicializar los estilos del sistema y printAddingNodes para agregar nodos HTML al sistema.
- **dom-html-elements.js:** Toma los métodos createAnchor para crear elementos de tipo `<a>`, createDialog para crear elementos tipo modal dialog, createElement para crear elementos generales del sistema y createHead para crear el head que guarda metadatos de la aplicacion para aplicar titulos e iconos de las dos SPAs del proyecto.
- **nodes-styles.js:** Importa todo el objeto `STYLES` que guarda los estilos de la aplicación.
- **tables.mjs:** Toma `tableElement`, `addHeaders` y `addContent` para crear las tablas y llenarlas.
- **fetch.mjs:** Toma `getData` para pedir los datos a las APIs.

### Footer y dialogs
El footer de la página muestra tres botones: Autores, Ayuda y Acerca De. Cada botón abre un dialog (ventana modal) con su información.

El contenido de cada dialog se crea afuera de `createDialog`, con `createElement`. Cada contenido es un `div` con un título (`h2`) y uno o varios párrafos (`p`). Los estilos de estos elementos se toman de `nodes-styles.js` (`dialogTitle` y `dialogText`). Luego, el contenido ya armado se le pasa a `createDialog`, junto con los estilos `buttonDialog` y `dialog`.`createDialog` devuelve también el botón de cerrar, así que main.js lo agrega a cada dialog con `appendChild`.

#### (Modificaciones)

Se implementa funciones flecha asíncronas para realizar las peticiones a las APIs. Para cada tabla, según su contenido, existe una función anónima especifica que realiza la petición a una API especializada.

### Tema y head
Lo primero que hace main.js es pedir las variables de entorno a la API env, con una función flecha asíncrona (`requestEnv`). Cuando la respuesta es exitosa, toma el tema del campo `env` y llama a `init(STYLES.body, env.theme)` para aplicar el tema. Si la respuesta falla, muestra `ERROR` en la consola.

Después crea el head de la página con `createHead`, con el icono `truck-fast-solid.png` y el título "Inicio - Gestion de Rutas".

### Dialogs de estadísticas

En la columna de opciones se agregaron cuatro botones que abren un dialog con una estadística cada uno:
- **Ver Turistas por Frecuencia a Destino:** Muestra los 3 turistas que más veces han visitado cada destino.
- **Ver Turistas por Guia:** Muestra los turistas de cada guía.
- **Ver Destinos Relacionados:** Muestra, para cada destino, los otros destinos que visitaron los turistas que fueron a él.
- **Ver Destinos por Turista:** Muestra los destinos que visita cada turista.

El contenido de cada dialog se crea afuera de `createDialog`, igual que el de Autores, Ayuda y Acerca De. Es un `div` con un título (`h2`), un párrafo (`p`) y una tabla creada con `tableElement` y `addHeaders`. Luego se le pasa a `createDialog` y el botón de cerrar se agrega al dialog con `appendChild`.

Cada tabla se llena con una función flecha asíncrona (`requestFrequentTourist`, `requestTouristOfGuide`, `requestRelatedDestinations` y `requestTouristsDestinations`). Cada una pide los datos a su API con `getData`, convierte el campo `data` de la respuesta con `JSON.parse` y agrega una fila a la tabla por cada elemento con `map` y `addContent`. Si la respuesta no es exitosa, se muestra `ERROR` en la consola. Las funciones se ejecutan una sola vez, al cargar la página.

Las columnas de cada tabla son:
- **Frecuencia:** Destino, Turista, DNI y Visitas.
- **Turistas por guía:** Turista, DNI y Guia.
- **Destinos relacionados:** Destino y Destino relacionado.
- **Destinos por turista:** Turista, DNI y Destino.

Las APIs no reciben parámetros. Devuelven todos los resultados y la tabla los muestra completos.

## routes.js

Es el documento principal del FrontEnd de la página de rutas turísticas. Su función es escribir lo que será mostrado en routes.html, agregando los elementos de manera dinámica, igual que main.js.

### Imports
routes.js importa los mismos módulos que main.js: `init` y `printAddingNodes` de **dom.js**, `createAnchor`, `createDialog`, `createElement` y `createHead` de **dom-html-elements.js**, el objeto `STYLES` de **nodes-styles.js**, `tableElement`, `addHeaders` y `addContent` de **tables.mjs**, y `getData` de **fetch.mjs**.

### Estructura
- **head:** Se crea con `createHead`, con el icono `truck-fast-solid.png` y el título "Rutas - Gestion de Rutas".
- **header:** Mismo panel de navegación de la página Inicio, con los enlaces a Inicio y Rutas.
- **main:** Muestra el título "Rutas turísticas" y la tabla de rutas, con las columnas Grupo, Guia, Destino, Transporte, Llegada y Salida.
- **footer:** Mismos botones y dialogs (Autores, Ayuda y Acerca De) de la página Inicio.

Igual que main.js, pide el tema a la API env con la función `requestEnv`. La tabla de rutas se llena con la función flecha asíncrona `requestRoutes`, que pide los datos a la API routes-query, los convierte con `JSON.parse` y agrega una fila por cada ruta con `map` y `addContent`. La tabla muestra 16 filas: las cuatro paradas de cada uno de los cuatro grupos.

## Modules

### dom.js

Es el módulo encargado de manipular e inicializar los estilos de la aplicación. Su funciones engloban el aplicar el tema a la página dependiendo de theme-config.js, cambiar colores y fuente de letras y proporcionar el método orquestador init, el cual inicializa todos los estilos aplicables a la página.

### imports
dom.js importa:
- **theme-config.js:** Importa la configuración de los temas (`THEME_CONFIG`) y la fuente de letra (`FONT`).

### exports
dom.js exporta:
- **init(bodyStyles, theme):** Método que inicializa el tema de la aplicación. Recibe los estilos del body y el nombre del tema (`light` o `dark`). Busca los colores de ese tema en `THEME_CONFIG` y aplica los estilos del body, el color de fondo, el color del texto y la fuente a la página.
- **print:** Imprime texto en la web
- **printAddingNodes:** Una de las funciones principales del módulo. Agrega nodos HTML al body.

El nombre del tema ya no se lee del HTML: llega desde main.js y routes.js, que lo obtienen de la API env.

### theme-config.js

Guarda la configuración de los temas de la aplicación mediante un JSON. Cuenta con dos posibles configuraciones
- **dark:** Tema oscuro de la aplicación
- **light:** Tema claro de la aplicación
Para el manejo de los temas, se selecciono una paleta de colores con los siguientes códigos hexadecimales:
- 1f7a8c
- bfdbf7
- 022b3a
- ffffff

Los temas de la aplicación se basan en cuatro atributos:
- **Color primario (primary-color):** El color principal del tema. Se utilizará para elementos principales del sistema.
- **Color secundario (secondary-color):** El color secundario del tema. Se utilizará para elementos secundarios del sistema o para detalles
- **Color de Fondo (background-color):** Es el color de fondo del sistema. 
- **Color Terciario (tertiary-color):** Es el color que complementa a los otros dos. Se utilizará para equilibrar al color primario y secundario
Dependiendo del tema, los colores toman un rol primario, secundario, de fondo o terciario. 

### dom-html-elements.js

Módulo para crear elementos HTML mediante el DOM. Es la base con la que main.js y routes.js construyen la página.

### exports
dom-html-elements.js exporta:
- **createElement(name, content, style, action):** Crea un elemento HTML de la etiqueta indicada. Recibe el texto que mostrará, un objeto de estilos y una función opcional que se ejecuta al hacer clic. Devuelve el elemento.
- **createAnchor(content, url, style):** Crea un enlace `<a>` con el texto, la dirección y los estilos indicados.
- **createDialog(id, buttonContent, dialogContent, buttonStyle, dialogStyle, closeButtonStyle):** Crea un dialog modal. Devuelve tres elementos: el botón que lo abre, el dialog y el botón de cerrar. El botón de cerrar no se agrega solo: quien llama la función debe agregarlo al dialog. Los botones se conectan al dialog mediante los atributos `commandfor` y `command` (`show-modal` para abrir y `close` para cerrar).
- **createHead(rel, href, type, title):** Crea el elemento `head` de la página, con un `link` para el icono (con los atributos rel, href y type) y un `title` con el título del documento. Para esto usa dos funciones internas: `createLink` y `createDocumentTitle`. Devuelve el elemento head.

### tables.mjs

Módulo para crear tablas de manera dinámica. Se usa en la página de Inicio para mostrar los listados de turistas, guías y destinos.

#### (Modifiaciones)

En la función anonima implementada en **tableElement**, se agrega la implementación del atributo **border** para el elemento html tipo tabla. Ahora dicha función anonima retorna el elemento tipo tabla creado, lo cual permite la facibilidad de añadir la tabla a otros elementos del DOM.

Las funciones anonimas almacenadas en **addHeaders** y **addContent** se encargan de crear y agregar a la tabla los elementos *thead* y *tbody* respectivamente.

### imports
tables.mjs importa `th` y `td` de **dom-html-basic-elements.js**, que generan las celdas de encabezado y de datos.

### exports
tables.mjs exporta:
- **tableElement:** Crea la tabla con un borde, devuelve el elemento html de tipo tabla.
- **addHeaders(htmlTable, elements):** Recibe la tabla y una lista de textos. Crea un `thead` con una fila de encabezados y lo agrega a la tabla.
- **addContent(htmlTable, data):** Recibe la tabla y una lista de textos. Crea un `tbody` con una fila de datos y lo agrega a la tabla. Se llama una vez por cada fila.

Por dentro usa tres funciones de apoyo: `rowElement` crea una fila `tr`, `insertRowContent` agrega una celda a una fila e `insertRow` agrega una fila a la tabla.

main.js y routes.js lo usan para mostrar los datos que devuelven las APIs: las tablas de turistas, guías, destinos y rutas, y las tablas de los dialogs de estadísticas.

### nodes-styles.js

Guarda todos los estilos de la aplicación en un objeto `STYLES`. Cada estilo es un objeto con propiedades de CSS, que se le pasa a `createElement` para aplicarlo. Los colores se toman de `actualTheme`, por eso cambian según el tema.

### imports
nodes-styles.js importa `THEME_CONFIG` de **theme-config.js**.
Los colores se toman de `actualTheme`, que en este módulo corresponde al tema `light` de `THEME_CONFIG`. El tema configurado en `.env` solo cambia el color de fondo y el color del texto del body, que aplica `init`, por lo que los estilos de este módulo siempre usan los colores del tema claro.

### exports
nodes-styles.js exporta el objeto **STYLES**, con los siguientes estilos:
- **body:** Estilos del body de la página.
- **header y footer:** Barras de color primario. El footer queda fijo en la parte de abajo de la página.
- **nav:** Posiciona los enlaces y botones al centro de la barra.
- **anchor:** Enlaces del menú de navegación.
- **main, leftCol y rightCol:** Sección principal y sus dos columnas.
- **cleanButton:** Botón rojo de limpiar la base de conocimientos.
- **button:** Botón general, con el color primario.
- **buttonDialogFooter:** Botones del footer que abren los dialogs.
- **dialog:** Ventana del dialog, con borde, esquinas redondeadas y colores del tema.
- **dialogTitle:** Título del dialog, con una línea debajo.
- **dialogText:** Texto de los párrafos del dialog.

### dom-html-basic-elements.js

Su función es ser un módulo de apoyo para el main.js. Guarda etiquetas de uso común en HTML tales como h1, h2, h3, etc. Al combinarlo con el método print de dom.js, se permite hacer combinaciones óptimas y funcionales que permiten escribir en HTML a través del main.
Exporta las funciones `h1`, `h2`, `h3`, `p`, `i`, `s`,`th`, `td` . Cada una recibe un texto y devuelve la etiqueta HTML como texto, listo para usarse con `print`.

### fetch.mjs

Modulo para realizar peticiones asincronas hacia las apis del proyecto. Una función flecha almacenada en la constante **getData**, recibe la ruta del la api y devuelve un objeto **promise** con el JSON donde se almacenan los datos enviados por la api. Si la petición falla, muestra el error en la consola y devuelve `false`. Modulo proporcionado en clase.

#### export

El modulo fetch exporta la constante getData, la cual almacena la función anonima para realizar el fetch.

# PHP

## APIs

### destination-query/index.php, guide-query/index.php, tourist-query/index.php

Todos los archivos APIs contienen la misma estructura de código, por tanto, su funcionamiento es el mismo. Mediante *include* se importa la variable con la función anonima almacenada desde el respectivo programa en *service*, el retorno será un arreglo de objetos JSON almacenado en el response.

### env/index.php

API que entrega las variables de entorno del proyecto. A diferencia de las demás, su respuesta no tiene `message` ni `data`: es un objeto JSON con el campo `status` en true y el campo `env`, un objeto con las variables definidas en el archivo `.env`. Actualmente la única variable es `theme`.

### routes-query/index.php

API de las rutas turísticas. Tiene la misma estructura que las APIs de turistas, guías y destinos: mediante *include* se importa la función anónima desde *service* y el response devuelve un objeto JSON con `status`, `message` y `data`, donde `data` es el arreglo de rutas.

### tourist-of-guide-query/index.php, frequent-tourist-query/index.php, related-destinations-query/index.php, tourists-destinations-query/index.php

Son las APIs de las estadísticas. Tienen la misma estructura que las anteriores: mediante *include* se importa la función anónima del respectivo programa en *service*, y el response devuelve un objeto JSON con los campos `status`, `message` y `data`. El campo `data` contiene el arreglo de resultados que genera el script de Python.

- **tourist-of-guide-query:** Turistas agrupados por guía.
- **frequent-tourist-query:** Turistas más frecuentes de cada destino.
- **related-destinations-query:** Destinos relacionados de cada destino.
- **tourists-destinations-query:** Destinos de cada turista.

Ninguna recibe parámetros.

## Service

### destination.php, guide.php, tourist.php

Los programas **destination.php**, **guide.php** y **tourist** brindarán el servicio a nuestro proyecto. Mediante consultas de swipl hacia la terminal de comandos mediante el uso de shell_exec en una función anónima. Además de manejar las consultas hacia la base de conocimientos, también redirecciona el output hacia los programas de servicios de Python que se encargan del formato del output. Código enseñado en clase.

### env.php

Servicio que lee el archivo `.env`, ubicado en la carpeta Código. Guarda en `$env` una función anónima que lee el archivo con `file` (sin saltos de línea ni líneas vacías) y, con `array_reduce`, convierte cada línea con formato `clave=valor` en un elemento de un arreglo asociativo. Se ignoran las líneas que no tienen `=`, como el encabezado `[THEME]`, y las que empiezan con `#`. La función recibe opcionalmente la ruta del archivo.

El archivo `.env` define el tema de la aplicación con la variable `theme`, que puede ser `light` o `dark`.

### routes.php

Servicio de las rutas. Funciona igual que los servicios de turistas, guías y destinos: ejecuta con `shell_exec` una consulta de `swipl` y redirige el resultado a un programa de Python. La consulta usa `forall` sobre la regla `ruta` e imprime una línea por parada con el formato `grupo,guia,destino,transporte,llegada,salida`. El número de franja no se imprime.

### tourist-of-guide.php, frequent-tourist.php, related-destinations.php, tourists-destinations.php

Son los servicios de las estadísticas. Funcionan igual que los anteriores: una función anónima ejecuta con `shell_exec` una consulta de `swipl` sobre la base de conocimientos y redirige el resultado hacia un programa de Python, que calcula la estadística. La función `$fix` reemplaza las comillas simples del resultado de Python por comillas dobles, para que el texto sea un JSON válido.

Hay dos consultas de Prolog distintas, ambas con `forall` para obtener todas las respuestas:
- **tourist-of-guide.php** busca el grupo de cada guía con `guia` y los turistas de ese grupo con `turista`. Imprime una línea por turista con el formato `nombre,dni,guia`.
- **frequent-tourist.php, related-destinations.php y tourists-destinations.php** usan la misma consulta. Por cada turista recorren las paradas de su grupo con `parada`. Imprimen una línea por cada visita con el formato `nombre,dni,destino`.

El hecho `parada(numero_grupo, numero_franja, destino)` indica en qué destino está cada grupo en cada franja de horario. Como los grupos rotan por los cuatro destinos sin coincidir, cada turista visita los cuatro destinos a través de su grupo. Esas visitas son los datos con los que se calculan las estadísticas.


# Python

## Service

### proccess-tourist-of-guide-data.py

Script que agrupa los turistas por guía. Recibe en la entrada estándar una línea por turista con el formato nombre,dni,guia. Devuelve un arreglo de objetos con todos los turistas, ordenados por guía.

#### imports
proccess-tourist-of-guide-data.py importa:
- *sys:* Se utiliza para leer los datos de la entrada estándar.

#### Variables
- *keys:* Lista con los nombres de los campos de cada turista: name, dni y guide.

#### Funciones
- *read_data():* Lee toda la entrada estándar, elimina los espacios sobrantes y devuelve una lista con una línea por elemento.
- *process_item(text):* Recibe una línea de texto y la separa por comas. Devuelve una lista con los valores.
- *process_data(items, keys):* Recibe una lista de líneas y la lista de claves. Por cada línea crea un diccionario que asocia cada clave con su valor.
- *times(elements, element):* Cuenta cuántas veces aparece un elemento dentro de una lista.
- *unique(elements):* Devuelve la lista sin elementos repetidos, conservando el orden en el que aparecieron por primera vez.
- *guides(tourists):* Devuelve los nombres de los guías, sin repetir.
- *tourists_by_guide(tourists):* Por cada guía, recorre la lista de turistas y se queda con los que le pertenecen. El resultado queda ordenado por guía.

El resultado se muestra con print. Todos los valores del diccionario se devuelven como texto.

### proccess-frequent-tourist-data.py

Script que obtiene los turistas más frecuentes de cada destino. Recibe en la entrada estándar una línea por visita con el formato nombre,dni,destino. Cuenta cuántas veces visitó cada turista cada destino y devuelve, por cada destino, los 3 turistas con más visitas, de mayor a menor.

#### imports
proccess-frequent-tourist-data.py importa:
- *sys:* Se utiliza para leer los datos de la entrada estándar.

#### Variables
- *keys:* Lista con los nombres de los campos de cada visita: name, dni y destination.

#### Funciones
- *read_data():* Lee toda la entrada estándar, elimina los espacios sobrantes y devuelve una lista con una línea por elemento.
- *process_item(text):* Recibe una línea de texto y la separa por comas. Devuelve una lista con los valores.
- *process_data(items, keys):* Convierte cada línea en un diccionario que asocia cada clave con su valor. Las líneas vacías se ignoran.
- *times(elements, element):* Cuenta cuántas veces aparece un elemento dentro de una lista.
- *unique(elements):* Devuelve la lista sin elementos repetidos, conservando el orden de aparición.
- *destinations(visits):* Devuelve los destinos que aparecen en las visitas, sin repetir.
- *tourists_of_destination(visits, destination):* Devuelve el nombre y el DNI de cada visita que corresponde al destino indicado.
- *count(elements):* Por cada turista distinto crea un diccionario con su name, su dni y la cantidad de visitas (count). Se identifica al turista por nombre y DNI juntos, de modo que dos turistas con el mismo nombre no se mezclan.
- *rank(counts, i):* Calcula la posición que le corresponde al elemento i en el orden descendente. Cuenta cuántos elementos tienen más visitas que él, o las mismas pero aparecen antes.
- *sort_desc(counts):* Ordena la lista de mayor a menor cantidad de visitas usando rank. En caso de empate se mantiene el orden de aparición.
- *top(counts, amount):* Devuelve los primeros amount elementos de la lista.
- *frequent_tourists(visits, amount):* Por cada destino, cuenta las visitas de cada turista, ordena y toma los primeros amount. Devuelve un diccionario por turista con destination, name, dni y count.

El resultado se muestra con print, con una cantidad fija de 3 turistas por destino. El campo count se devuelve como número.

Con el itinerario actual, cada turista pasa una sola vez por cada destino, por lo que todos los conteos son 1. El script está listo para mostrar diferencias si algún turista repite un destino.

### proccess-related-destinations-data.py

Script que obtiene los destinos relacionados con cada destino. Dos destinos están relacionados cuando un mismo turista visitó ambos. Recibe en la entrada estándar una línea por visita con el formato nombre,dni,destino y devuelve pares de destinos relacionados.

#### imports
proccess-related-destinations-data.py importa:
- *sys:* Se utiliza para leer los datos de la entrada estándar.

#### Variables
- *keys:* Lista con los nombres de los campos de cada visita: name, dni y destination.

#### Funciones
- *read_data(), process_item(text) y process_data(items, keys):* Leen la entrada y convierten cada línea en un diccionario, igual que en los otros scripts.
- *times(elements, element) y unique(elements):* Cuentan las apariciones de un elemento y eliminan los repetidos.
- *destinations(visits):* Devuelve los destinos que aparecen en las visitas, sin repetir.
- *dnis_of_destination(visits, destination):* Devuelve el DNI de cada turista que visitó el destino indicado.
- *other_destinations(visits, destination):* Devuelve, sin repetir, los demás destinos que visitaron esos mismos turistas.
- *related_destinations(visits):* Por cada destino, crea un diccionario con destination y related por cada destino relacionado.

El resultado se muestra con print. Con el itinerario actual, todos los turistas pasan por los cuatro destinos, por lo que cada destino está relacionado con los otros tres y el resultado tiene 12 pares.

### proccess-tourists-destinations-data.py

Script que obtiene los destinos que visita cada turista. Recibe en la entrada estándar una línea por visita con el formato nombre,dni,destino. Devuelve una fila por cada turista y cada destino que visitó, sin repetir.

#### imports
proccess-tourists-destinations-data.py importa:
- *sys:* Se utiliza para leer los datos de la entrada estándar.

#### Variables
- *keys:* Lista con los nombres de los campos de cada visita: name, dni y destination.

#### Funciones
- *read_data(), process_item(text) y process_data(items, keys):* Leen la entrada y convierten cada línea en un diccionario, igual que en los otros scripts. Las líneas vacías se ignoran.
- *times(elements, element) y unique(elements):* Cuentan las apariciones de un elemento y eliminan los repetidos.
- *tourists(visits):* Devuelve el nombre y el DNI de cada turista, sin repetir.
- *destinations_of_tourist(visits, dni):* Devuelve los destinos del turista con ese DNI, sin repetir.
- *tourists_destinations(visits):* Por cada turista y cada uno de sus destinos, crea un diccionario con name, dni y destination.

El resultado se muestra con print. Con el itinerario actual, cada uno de los 25 turistas visita los 4 destinos, por lo que el resultado tiene 100 filas.
