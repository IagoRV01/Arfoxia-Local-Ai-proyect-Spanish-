# Changelog

Todos los cambios relevantes de Arfoxia se documentan en este archivo.
El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)
y las versiones del proyecto siguen versionado semántico.

## [Sin publicar]

### Corregido — Herramientas con adjuntos en escritorio y Expo Go — 2026-12-18

- Los encargos escritos con capturas o archivos conservan las herramientas
  del chat durante la ejecución y la comprobación, aunque no se active el
  modo de programación. El escritorio y Expo Go usan el mismo catálogo.
- Se respetan los permisos locales, las consultas solo web y el análisis
  de adjuntos sin órdenes. Un archivo no autoriza por sí solo abrir enlaces
  ni interrumpir el PC.

### Añadido — Visión nativa en Qwen 4 y Qwen 3.8 Obliterated — 2026-12-18

- Los perfiles Dual con proyector analizan adjuntos y capturas directamente,
  sin cambiar de modelo. Mantienen las herramientas, la recuperación de
  llamadas incompletas, las dos GPU y los 16.384 tokens de contexto.
- El instalador admite `--vision`, verifica los proyectores y reutiliza los
  pesos existentes. El gestor reserva VRAM para visión y Expo Go distingue
  las instalaciones con visión de las que solo admiten texto.

### Corregido — Proyectos 3D incompletos y capturas en perfiles de texto — 2026-12-18

- Arfoxia descarta las escrituras y comandos que copian notas internas de
  código omitido. El visor identifica esas notas en HTML antiguo y explica
  cómo repararlo en vez de mostrar una página en blanco.
- Al adjuntar una imagen a Qwen 4 compacto u Obliterated, el chat conserva el
  archivo y explica cómo continuar con Dual estándar o solo texto, sin marcar
  el trabajo como fallido ni cambiar de modelo automáticamente.

### Corregido — Encargos largos con Qwen 3.8 Obliterated — 2026-12-18

- Activa el razonamiento predeterminado de Obliterated sin enviar el nivel
  `high` que provocaba un error 500 antes de generar la respuesta.
- Espera hasta cinco minutos en vez de dos para recibir la primera llamada
  de herramienta cuando Ollama está preparando argumentos largos.
- Divide los encargos en pasos cortos, descarta las llamadas truncadas y
  vuelve a pedir una vez el paso pendiente con hasta 6.144 tokens. Conserva
  los pasos confirmados, los 16.384 tokens de contexto y el reparto 65/35.

### Corregido — Encargos largos con Qwen 4 Dual — 2026-12-18

- Amplía la salida de 2.048 a 4.096 tokens por turno y divide los encargos
  en llamadas más pequeñas. Mantiene el contexto de 16.384 y el reparto 59/41.
- Si Ollama corta los argumentos de una herramienta, Arfoxia descarta la
  generación incompleta y pide una vez el siguiente paso, con hasta 6.144
  tokens. Conserva los resultados previos y no ejecuta comandos parciales.

### Mejorado — Qwen 3.8 Obliterated y seguimiento de encargos — 2026-12-18

- Cambia el reparto Dual de 72/28 a 65/35 con 16.384 tokens. La comprobación
  previa usa los pesos y las cachés medidos en ambas tarjetas, manteniendo
  el límite de 7 GiB en la GPU de juego, incluido el escritorio.
- Si Ollama devuelve un error HTTP después de ejecutar herramientas, Arfoxia
  indica el código y conserva los resultados sin repetir acciones.

### Corregido — Herramientas de Qwen 4 en modo Dual — 2026-12-18

- Corrige el error HTTP 500 al iniciar un chat con herramientas de archivo.
  Ollama recibe los parámetros en la raíz del esquema y se conservan las
  restricciones específicas de cada operación.
- Si Ollama responde con un error HTTP, Arfoxia muestra el código y marca
  el encargo como bloqueado en lugar de indicar que el modelo está desconectado.

### Corregido — Chat vacío en Expo Go — 2026-12-17

- Los avisos «Empieza este chat» y «Crea una conversación» se muestran
  al derecho y con la estrella en azul claro sobre el fondo oscuro.
  Los chats con historial siguen abriéndose en el último mensaje.

### Mejorado — Qwen 4 Dual a 16.384 tokens — 2026-12-17

- Cambia el reparto de capas de 69/31 a 59/41 para aprovechar más la GPU
  de 8 GB. Calcula la VRAM por tarjeta con los pesos medidos y las cachés
  de atención e indexación, sin contar como VRAM las tablas de entrada en RAM.
- Se mantienen los límites de memoria y las comprobaciones de carga en
  ambas GPU, sin trasladar capas a la CPU.

### Mejorado — Gestor de GPU en Windows, web y Expo Go — 2026-12-17

- Separa los perfiles de una y dos GPU en Windows. Las consultas de
  telemetría ya no desactivan los botones ni sobrescriben una selección nueva.
- En Expo Go se puede pulsar toda la tarjeta del perfil. Indica la carga
  y los errores junto al modelo, evita envíos duplicados y refresca las GPU
  en primer plano. La web incorpora los seis perfiles y la liberación de VRAM.
- Muestra el margen de memoria de las dos tarjetas y el déficit estimado
  de los perfiles Dual de texto sin modificar los límites ni los permisos.

### Actualizado — Contexto de la IA local — 2026-12-17

- Amplía de 4.096 a 16.384 tokens el contexto de Qwen 4 35B-A3B Dual y de
  Qwen 3.5 4B en ambas GPU individuales. Migra una sola vez los valores
  anteriores del 4B sin cambiar otros modelos, ajustes personalizados ni la pausa.
- La comprobación previa de los perfiles Dual de texto incluye una estimación
  de la caché KV sin elevar los límites de VRAM ni cambiar el reparto de capas.
- El gestor de GPU identifica el perfil Dual activo y su ventana de contexto.

### Actualizado — Parche de compatibilidad Expo 58.1.4 — 2026-12-17

- Actualiza Expo a 58.1.4 estable y comprueba la alineación con la CLI
  oficial. Conserva el SDK 58, React Native 0.88.2 y SecureStore 58.0.4.
- Mantiene los identificadores, las claves de emparejamiento y la ruta
  privada. No modifica la aplicación nativa Expo Go ni el backend.

### Actualizado — Parche de compatibilidad Expo 58.1.3 — 2026-12-12

- Actualiza Expo a 58.1.3 estable y alinea React Native 0.88.2,
  expo-camera 58.0.15 y expo-file-system 58.0.18 con la CLI oficial.
- Conserva el SDK 58, las claves de SecureStore, los identificadores y la
  ruta privada. No modifica la aplicación nativa Expo Go ni el backend.

### Actualizado — Expo 58.1.2 compatible con Expo Go — 2026-12-09

- Actualiza Expo a 58.1.2 estable y alinea expo-file-system 58.0.17,
  expo-secure-store 58.0.4 y expo-status-bar 58.0.6 con la CLI oficial.
- Mantiene SDK 58, React Native 0.88.1, los identificadores, las claves
  de SecureStore y la ruta privada. No modifica el backend ni la
  aplicación nativa Expo Go instalada en el iPhone.

### Corregido — Herramientas de los perfiles Dual de texto — 2026-12-07

- Qwen 3.8 27B Obliterated y Qwen 4 35B-A3B compacto entran en el
  mismo flujo de programación y herramientas que Dual estándar, con los
  permisos y verificaciones existentes. Las capturas siguen disponibles
  para el usuario; los perfiles de texto reciben su resultado sin intentar
  interpretar la imagen ni bloquear el resto de la tarea.

### Añadido — Perfiles de texto para dos GPU — 2026-12-07

- Añade Qwen 3.8 27B Obliterated y Qwen 4 35B-A3B compacto como perfiles
  Dual opcionales en el Gestor de GPU y en PC de la app móvil. Mantiene el
  Dual original, los modelos instalados y los permisos existentes.
- Permite descargar e importar los GGUF con SHA-256 verificado en una
  biblioteca local separada. Los perfiles no se seleccionan automáticamente:
  necesitan un modelo instalado, ausencia de juegos y verificación de
  VRAM en ambas GPU sin descarga de capas a RAM.

### Actualizado — Mantenimiento de Expo Go y dependencias — 2026-12-02

- Actualiza Expo a 58.1.1 estable y expo-file-system a 58.0.16 con la CLI
  oficial, conforme al registro de compatibilidad de Expo Go para SDK 58.
- Renueva cross-spawn 7.1.2, ws 7.5.14 y terser 5.51.4 dentro de los rangos
  compatibles para resolver los avisos críticos/altos y de mapas de fuentes de npm.
  No usa actualizaciones forzadas ni baja a otra generación de SDK.
- Conserva chats, SecureStore, identificadores, sesiones de Expo, Tailscale
  privado y ajustes de IA/GPU; no requiere cambios de código ni del backend.

### Actualizado — Expo 58.1 compatible con Expo Go — 2026-11-26

- Actualiza Expo de 58.0.26 a 58.1.0 estable, recomendado para SDK 58 por el
  registro oficial de versiones de Expo y publicado como `latest` en npm.
- Alinea expo-file-system 58.0.15, expo-image 58.0.19 y expo-splash-screen
  58.0.15 mediante la CLI oficial; conserva React Native 0.88.1 y React 19.3.
- Mantiene identificadores, SecureStore, chats, sesiones, ruta privada de
  Tailscale y ajustes de IA/GPU. No requiere cambios del código de la app.

### Corregido — El chat abre en el último mensaje — 2026-11-25

- El historial móvil usa una lista invertida con el mensaje más reciente en
  el desplazamiento cero, sin estimar la altura de mensajes largos o imágenes.
- Al abrir el chat o volver a Expo Go, muestra el último mensaje y reajusta
  la posición tras los cambios de tamaño del historial o del teclado.
- Si subes a leer o cargas mensajes anteriores, conserva tu posición sin
  arrastrarte hacia abajo durante las sincronizaciones. No cambia el orden
  guardado, los chats, los adjuntos ni las credenciales.

### Añadido — Estadísticas de la BC-250 en la app — 2026-11-20

- La sección PC permite alternar entre «Este PC» y «BC-250», sin mezclar los
  modelos ni las GPU de Windows con el equipo Bazzite.
- Consulta CPU, RAM, disco de datos, tiempo encendida y sensores AMD de
  temperatura, memoria gráfica y potencia SoC mediante la conexión SSH ya
  registrada. Los sensores ausentes se indican como no disponibles.
- Actualización cada 20 segundos solo con la pantalla remota activa; caché
  breve compartida, tiempos límite y estado sin conexión sin cifras antiguas.
  No instala servicios, abre puertos ni modifica Sunshine o modelos de IA.

### Corregido — Escritura visible con el teclado del iPhone — 2026-11-20

- El chat comparte un único ajuste de teclado con la ventana principal y usa
  el margen superior real de iOS, en lugar de un desplazamiento fijo de 8.
- La navegación y el acceso a juegos se ocultan mientras se escribe; el
  historial cede espacio al campo multilínea y al botón de enviar. Arrastrar
  el historial permite cerrar el teclado sin perder el borrador.
- Alinea las siete dependencias señaladas por expo-doctor con SDK 58 estable
  mediante la CLI oficial (Expo 58.0.26 y safe-area-context 5.11.1 incluidos).
  Sin cambio de generación de SDK, emparejamiento, chats, credenciales ni modelos.

### Corregido — Superposiciones que tapan a Arfoxia en el escritorio — 2026-11-11

- En Windows, Arfoxia recupera su capa cuando una superposición transparente
  a los clics queda por delante, incluso si la mascota sigue marcada como
  visible y «siempre encima». Solo interviene si falla la comprobación sobre
  un píxel del sprite, sin quitar el foco ni pasar por encima de ventanas
  interactivas, y respeta el ajuste «Siempre visible».
- Si la cama queda delante al restaurar el escritorio, vuelve a colocar el
  sprite dormido por encima del colchón, sin despertarlo.

### Corregido — Arfoxia vuelve a aparecer sin abrir el chat — 2026-11-11

- El vigilante recupera la mascota cuando Windows oculta, minimiza o retira
  su ventana de la capa superior, incluso si Qt aún la considera visible.
  No roba el foco y respeta el ajuste «Siempre visible».
- Si un arrastre pierde el evento de soltar, recupera la posición sin simular
  que se ha soltado sobre la cama. Respeta los viajes activos y reinicia la
  animación al volver manualmente a este PC.

### Optimizado — Modelos y GPU medidos en el equipo real — 2026-11-03

- Dual pasa de reparto 86/14 a 75/25 y batch 128 para dejar margen al escritorio,
  caché y cálculo en la tarjeta de 16 GB. Fija MTP de un token en la API oficial
  en lugar de heredar los cuatro borradores predeterminados de Ollama 0.40.14.
  Conserva Qwen 3.8 27B Q4, contexto 32K, High/extra high, herramientas, visión,
  caché Q8, Flash Attention, residencia manual y vigilancia cada 20 segundos.
- Servidores propios de una GPU aíslan también variables heredadas de otros
  perfiles y conservan la ruta compartida de modelos. Los turnos solicitan
  todas las capas en GPU. Falta de memoria en Potencia se explica sin cambiar
  silenciosamente de modelo ni recurrir a capas en CPU.
- Añade benchmark optativo aislado, de modelos ya instalados, y un informe con
  resultados y límites. Dual elegido: 30–33 tok/s en caliente en pruebas cortas;
  4B: 58–59; 9B: 44. Los 43 tok/s de MTP 4 no se adoptan por falta de margen en
  una de sus pasadas. Potencia en una sola GPU no cumple el margen actual.
- Ninguna descarga de modelos, escritura de chats ni cambio de contexto,
  credenciales, conexiones de pantalla, controladores o ajustes de Windows.
- Validación: 1.225 pruebas Python superadas y benchmark reproducible ejecutado.
  Dual High con 18.758 tokens de entrada: 28,7 tok/s en caliente, 25,7 segundos
  de procesamiento de entrada. IA pausada y ningún modelo residente al terminar
  las pruebas; la carga/descarga del servidor temporal no altera esa preferencia.

### Corregido — Limón y cama separados del puntero con DPI mixto — 2026-11-01

- La capa temporal de colocación deja de abarcar la unión de todos los
  monitores: se vincula al monitor bajo el puntero y a su DPI nativo antes de
  fijar su geometría. Al cruzar a otra pantalla se recoloca y readapta; no
  interpreta los huecos lógicos de Windows como parte de otro monitor.
- La vista previa usa `mapFromGlobal` y el clic convierte su posición local
  mediante `mapToGlobal`, evitando un desplazamiento entre el objeto visible
  y el destino cuando cambia el escalado. Conserva Esc, clic derecho, tiempo
  máximo y liberación de teclado/cursor. No cambia el tamaño de la mascota.
- Regresión de limón y cama con 4K/150 %, Full HD, monitores desplazados,
  huecos, desconexión y cambio de geometría; clic con coordenadas globales
  desactualizadas. Prueba nativa aislada en el monitor real: ventana y pantalla
  a DPR 1,5, vista previa y puntero coincidentes para ambos objetos; Esc libera
  la interacción. La captura del controlador no permite certificar el aspecto
  visual completo: se verifica la geometría y queda pendiente confirmación del usuario.
- Validación completa: 1.224 pruebas Python superadas. Sin cambios en modelos,
  chats ni credenciales; la herramienta de control de Windows se usó solo en
  una ventana de prueba aislada que se cerró al terminar.

### Ajustado — Mascota más pequeña y tamaño seleccionable — 2026-11-01

- El menú de clic derecho incorpora «Tamaño de Arfoxia»: 50 %, 75 %, 100 % y
  125 % respecto a la referencia original. Se aplica al instante y se guarda
  para siguientes inicios, manteniendo la proporción entre Full HD y 4K.
- Se selecciona 75 % en la instalación local a petición del usuario: mascota
  un 25 % más pequeña. Los textos, controles, objetos e IA no cambian de tamaño
  ni de configuración. La preferencia local no se publica con el código.
- Pruebas de selección del menú, persistencia, rechazo de tamaños inválidos,
  ausencia de cambios en otras preferencias y escala sin acumulación.
- Validación: 1.220 pruebas Python superadas; tamaño local guardado en 3×,
  equivalente al 75 % de la referencia anterior 4×.

### Corregido — Proporción común de mascota e interfaz entre 1080p y 4K — 2026-11-01

- Una única referencia 1920×1080 para mascota, objetos, cursor de colocación,
  texto, controles y ventanas. En 4K cada medida física duplica su referencia
  Full HD para ocupar la misma proporción de pantalla; se divide por el DPR
  nativo de Qt para no sumar dos veces el escalado de Windows.
- Se elimina el redondeo del sprite al siguiente múltiplo entero que lo hacía
  demasiado grande. En 4K/150 %, la preferencia 4× usa exactamente 16/3 lógicos
  y 8× físicos, en vez de 6× lógicos/9× físicos. Los buffers se dibujan con DPR
  explícito y vecino más próximo; tamaños, máscaras y colisiones usan unidades
  lógicas. No cambia la preferencia de tamaño guardada.
- Cama, limón y baya comparten el factor y se readaptan al monitor de destino.
  Los límites mínimos/máximos de paneles, márgenes de documentos Markdown,
  esquinas y colas de bocadillos escalan con la misma referencia, sin acumular
  cambios al volver a Full HD. No modifica ajustes globales de Windows ni IA.
- Pruebas cruzadas de mascota, objetos, máscara, cursor, fuentes y ventanas
  para 4K al 100/125/150/200/250 %, reversibilidad y límites del escritorio.
- Validación: 1.218 pruebas Python superadas. Escritorio recargado con identidad
  de proceso verificada y sin trabajos activos; IA pausada y cero modelos
  residentes antes y después. La percepción final en el monitor queda pendiente
  de confirmación del usuario; no se afirma una validación visual presencial.

### Corregido — Tamaño de la mascota en 4K — 2026-11-01

- La escala por monitor se aplica también al sprite, no solo a textos y cursor:
  con la preferencia habitual 4×, se muestra a 6× lógicos en 4K al 150 %, a 8×
  en 4K al 100 % y a 4× en Full HD o 4K al 200 %. Escalado entero con vecino más
  próximo, sin suavizar el pixel art ni modificar la preferencia guardada.
- El contenedor transparente deja de estar limitado a 420 píxeles. Crece para
  alojar las animaciones y evita que sus fotogramas grandes reduzcan toda la
  mascota a 3×. Se limita al espacio disponible en pantallas pequeñas.
- Conserva el ancla de los pies al cambiar de monitor/tamaño y recalcula la
  máscara de transparencia incluso cuando solo cambia el contenedor. Mantiene
  los límites de pantalla, los viajes y el arrastre sin alterar IA, GPU o chats.
- Validación: 1.209 pruebas Python superadas, incluidas escalas 4K, ancla de
  posición, ausencia de acumulación y máscara tras redimensionar. Aplicado al
  escritorio sin trabajos activos, conservando IA pausada y cero modelos.

### Corregido — Legibilidad de la interfaz y cursor en 4K — 2026-11-01

- Escalado de legibilidad por monitor en coordenadas lógicas Qt: compensa 4K
  al 100/150 %, sin duplicar el escalado nativo cuando Windows ya está al 200 %.
  Conserva la escala habitual de Full HD y evita agrandar un ultrapanorámico
  de 1080 píxeles de altura solo por su anchura. No cambia ajustes de Windows.
- El cursor de limón/cama, el aviso de colocación y su tipografía se adaptan
  al monitor bajo el puntero. El aviso se centra en ese monitor, admite ajuste
  de líneas y conserva el punto real del clic. Pixmaps con DPR explícito para
  mantener nitidez y alineación en monitores de distinta densidad.
- Chat completo y rápido, gestor GPU, emparejamiento, seguridad, viaje, panel
  PS4, bocadillos y menús reciben texto/controles más legibles. El escalado de
  ventanas y estilos es reversible, no se acumula entre aperturas y excluye
  diálogos hijos independientes. No altera modelos, GPU, memoria ni chats.
- Pruebas de Full HD, 4K al 100/150/200 %, ultrapanorámicos, ida/vuelta entre
  pantallas, panel en monitor activo y coincidencia entre cursor y clic.
- Validación: 1.204 pruebas Python superadas y render aislado del aviso/cursor.
  Monitor real detectado como 2560×1440 lógicos a DPR 1,5 (4K/150 %) y secundario
  Full HD a DPR 1. Proceso de escritorio recargado sin trabajos activos,
  manteniendo la pausa de IA y cero modelos residentes. No se modifica Expo Go
  ni el tamaño del puntero global de Windows.

### Corregido y añadido — Mascota visible e IA apagable para jugar — 2026-10-31

- Recuperación de la mascota al cambiar resolución, DPI, zona útil o monitores:
  escucha eventos de pantalla y comprueba cada dos segundos que el sprite siga
  visible. Reubica el dibujo real, adapta la escala al espacio disponible y
  conserva coordenadas negativas de monitores secundarios. Cancela rutas
  obsoletas, restaura la cama y reconstruye la máscara gráfica tras el cambio.
  No interrumpe el arrastre ni hace reaparecer una mascota enviada a otro equipo
  o una ventana cerrada al salir. La opción Mostrar también recupera su posición.
- Botón **Apagar IA · liberar VRAM** en el chat de Windows y la pestaña PC de
  Expo Go. Para los servidores privados de Dual y GPU de juego, descarga todos
  los modelos residentes del Ollama principal y verifica que no quede ninguno.
  No elimina modelos del disco, chats ni adjuntos; la mascota sigue funcionando.
- Pausa persistente en configuración: ni enviar mensajes, ni los precargadores,
  ni el selector adaptativo reactivan la IA. **Activar IA local** vuelve al perfil
  Normal (carga bajo demanda); elegir Potencia/Dual/Ligero también es activación
  manual. El gestor permite reactivar Normal aunque fuese el último perfil.
- Operación serializada con los turnos/cambios de GPU, sin interrumpir acciones
  del PC en curso. Errores de descarga no afirman haber liberado la memoria y
  mantienen la pausa; cancelaciones liberan el indicador de cambio sin soltar
  el bloqueo de otro turno. La API devuelve un conflicto claro al hablar apagada.
- Ollama cerrado no provoca un falso error de descarga si se verifica que el
  puerto loopback habitual no escucha. La activación manual arranca, si hace
  falta, el ejecutable instalado en segundo plano y fijado a la GPU de IA;
  reutiliza un servidor disponible y nunca descarga modelos de Internet.
- Validación automatizada de resolución reducida/negativa, visibilidad,
  arrastre, viaje, pausa persistente, descarga total, errores y reactivación.
  No puede garantizar superposición sobre juegos en pantalla completa exclusiva
  ni sustituye una comprobación visual en el iPhone.
- Validación final: 1.193 pruebas Python pasan. Durante una ejecución anterior,
  tres pruebas de adjuntos se bloquearon al caer el espacio libre de C: por
  debajo de 20 GiB. Pasaron en diagnóstico temporal aislado y la suite completa
  pasó sin simulación cuando el espacio libre volvió a superar esa reserva;
  no se redujo la protección de producción ni se borraron datos del propietario.
  69 pruebas móviles, tipos TypeScript, 20/20 controles de Expo Doctor y export
  iOS correctos. Parches compatibles alineados por CLI a Expo 58.0.22, React
  Native 0.88.1 y módulos recomendados; no hay migración de SDK. Auditoría npm:
  12 avisos moderados transitivos, ninguno alto/crítico; sin `audit fix --force`.
- Aplicado al proceso de escritorio tras verificar ausencia de trabajos activos.
  Prueba real de apagado/reactivación y rechazo HTTP 409 del chat apagado, sin
  generar contenido, crear conversaciones ni cargar/descargar archivos de modelos.
  Metro reiniciado solo tras verificar su identidad y raíz; manifiesto SDK 58 y
  bundle iOS responden tanto en loopback como por la ruta privada de Tailscale.

### Añadido — PIN de Moonlight a Sunshine de la BC-250 desde Arfoxia — 2026-10-26

- Selector **Jugar · PC / BC-250** en Expo Go, con estado y PIN ligados al destino
  explícito. Mantiene el contrato anterior para Windows, borra el PIN al cambiar
  de equipo, rechaza respuestas de otro destino y evita dobles envíos. El contador
  de clientes no afirma que el iPhone actual ya esté vinculado.
- Puente efímero por el alias SSH registrado de la BC-250, con clave de host
  estricta, sin túneles/listeners ni instalación remota. Solo permite estado y
  PIN en el Sunshine de loopback; sin proxy/redirect, reinicios de Sunshine,
  restablecimiento de cuentas ni eliminación de certificados existentes.
- Cuenta de Sunshine introducida en cuadro nativo privado de Windows y validada
  antes de guardarse con DPAPI/ACL, separada de la del PC. Credenciales y PIN por
  stdin dentro de SSH, nunca en argv, móvil, chat o auditoría. Errores distinguen
  credenciales rechazadas de fallos de conexión/API. Respeta la política local
  de autorización y el límite de cinco envíos de PIN por minuto.
- Estado posterior fallido no reenvía un PIN ya aceptado. Indica que la BC-250
  necesita Tailscale conectado para jugar fuera de casa, aunque el puente de PIN
  siga funcionando a través del PC. No modifica cuentas de Tailscale ni GPU/IA.
- Parcheo compatible a Expo 58.0.19, FileSystem 58.0.11 e Image 58.0.17 para
  superar las recomendaciones actuales del SDK 58, sin migrar de versión mayor.
  Auditoría: cinco avisos altos transitivos, ninguno crítico; no se fuerza
  downgrade ni `audit fix --force`.
- Validación: 1.170 tests Python, 68 tests móviles, tipos TypeScript, 20/20
  controles Expo Doctor y exportación iOS. API autenticada y bundle probados
  en el servidor activo; se conservó el modo Normal sin trabajos en curso.
  Cuenta real de la BC-250 verificada y el propietario confirma que envió el PIN
  desde Expo Go y Moonlight completó el emparejamiento.

### Corregido — Compatibilidad con Expo Go SDK 58 — 2026-10-23

- Migración de SDK 57 a Expo 58.0.17, React Native 0.88.0 y React 19.3.0;
  módulos nativos, tipos, áreas seguras y WebView 14.0.1 alineados mediante la
  CLI oficial. Corrige los encabezados/pies opcionales de las listas para los
  tipos estrictos de React Native, sin cambiar selección ni creación de chats.
- Servidor Metro del proyecto reiniciado tras verificar raíz, proceso y puerto;
  manifiesto `exposdk:58.0.0` y bundle iOS responden en local y por Tailscale.
  No cambia identificadores, llavero SecureStore, emparejamiento, datos de chats,
  API privada ni configuración/residencia de modelos y GPU. El propietario
  confirma que Arfoxia vuelve a cargar correctamente en Expo Go del iPhone.
- Automatización local de Codex configurada para revisar cada seis horas las
  versiones estables con soporte confirmado de Expo Go y realizar migraciones
  comprobadas antes de publicar. Requiere PC encendido y Codex abierto; no es
  detección instantánea del cliente iPhone ni se instala al clonar el proyecto.
  Solo avisa ante migraciones, fallos relevantes o decisiones necesarias.
- Parches compatibles de `markdown-it` y `brace-expansion`; auditoría final:
  cuatro avisos altos, ninguno crítico, en `node-forge` y la cadena de firma de
  Expo CLI. No se fuerza la degradación a Expo 44 propuesta por npm.
- Validación: tipos TypeScript, 65 tests móviles, 20/20 controles de Expo Doctor,
  dependencias compatibles, exportación iOS y siete tests del supervisor Metro.

### Corregido — Respuestas web bloqueadas por el modo de trabajo continuo — 2026-10-22

- Las consultas informativas pueden terminar con una respuesta normal tras
  buscar o usar herramientas de lectura, sin exigir `finish_task`. Corrige el
  falso aviso de «El modelo no está avanzando» de las consultas de tiempo y
  comparación de modelos; si falla el proveedor, permite explicar la limitación.
- Reconoce peticiones como «me gustaría que buscaras» y limpia el saludo de la
  consulta. Conserva negaciones, fechas relativas y la conversación seleccionada.
- Mantiene la detección de promesas sin acción, generaciones truncadas y el
  cierre verificado de encargos que requieren archivos o acciones del PC. Las
  búsquedas informativas no reciben herramientas de ejecución local adicionales.
  No cambia modelos, configuración GPU ni residencia manual.
- Regresiones con las dos consultas de la captura, respuestas tras búsquedas,
  errores del proveedor y separación entre consultas y encargos. El modelo se
  simula en estos tests; comprobación independiente de búsqueda real: tres
  resultados con enlaces verificados. Fixture de programación sin caché `.pyc`
  para evitar resultados obsoletos al editar archivos del mismo tamaño.
- Validación: 78 pruebas focalizadas y 1.133 pruebas Python de la batería completa
  superadas. En intentos anteriores tres tests de adjuntos se detuvieron por
  espacio libre inferior a la reserva; la ejecución final pasa con espacio real
  suficiente, sin reducir la reserva ni borrar datos.

### Mejorado — Agente de código integrado para Qwen 3.8 27B Dual — 2026-10-21

- Perfil automático para encargos explícitos de programación: inspeccionar,
  plan breve, cambios incrementales, comandos/tests y cierre con comprobación.
  Compartido por PC/móvil; preguntas normales y otros modelos no se convierten
  en encargos. No añade pesos, entrenamiento, dependencias globales ni nube.
- `replace_text` con ancla única y SHA-256 de `read_file`, escritura atómica y
  mismas autorizaciones/protecciones. Rechaza versiones obsoletas, ambigüedad y
  no-ops; conserva BOM/CRLF y oculta fragmentos de código en auditoría/contexto.
- Registro acotado de cambios/comprobaciones para tareas largas. El cierre de
  código exige ejecución correcta posterior a la última edición; leer o calcular
  no vale y las ejecuciones fallidas no se ocultan con una lectura posterior.
- Documentación web y herramientas locales pueden coexistir en un encargo de
  código. Adjuntos no otorgan autoridad; solo una petición explícita del dueño
  habilita implementación. Apertura/captura para verificar interfaces; solo la
  última captura de herramienta se mantiene en inferencia, sin borrar archivos.
- Mayor margen antes de recuperar una generación sin progreso (300 s/24.000
  caracteres en código). Conserva Extra High inicial, contexto 32K, parámetros
  GPU, residencia manual y vigilancia cada 20 s; no habilita offload a RAM.
- Validación: pruebas de perfil/edición/autorización/continuidad y ciclo real
  `unittest` fallido → cambio puntual → `unittest` correcto. El modelo se simula
  en esa integración; no se presenta como benchmark nuevo de Qwen o de VRAM.
  1.101 pruebas Python superadas, con las opciones GPU/residencia sin cambios.

### Añadido — Acceso a PS4 desde Paseo entre dispositivos — 2026-10-21

- PS4/GoldHEN aparece en la lista como control de menú experimental, con un
  botón específico y ventana de configuración de IPv4 privada y cliente v10/v11.
  La selección de Bazzite/SSH se conserva al refrescar y mantiene su flujo actual.
- Acceso al panel de sesiones existente, solo mediante clic explícito, sin
  carga de payloads, autoarranque, falso estado conectado ni ocultar la mascota
  del PC. Se informa que requiere una prueba ya cargada y que las finalizadas
  no se reinician; no se anuncia todavía paseo permanente ni soporte en juegos.
- Dirección y versión se guardan únicamente en configuración local, sin
  publicarlas. Se rechazan direcciones públicas/ambiguas, revisiones desconocidas
  y configuración dañada; no se duplican paneles desde la misma ventana.
- Validación: pruebas de launcher, interfaz Qt sin pantalla, conservación de
  selección y flujo SSH, ausencia de viajes/cargas implícitos y protocolo PS4.
  1.077 pruebas Python pasan y ambas ventanas se revisaron visualmente.

### Añadido — Sesiones PS4 repetibles y explícitas — 2026-10-21

- Variante experimental v10: iniciar, retirar y volver a mostrar sin recargar
  el módulo ni recrear imágenes/widgets. Recursos propios constantes de 256 KiB,
  arranque oculto y primera orden usada solo como referencia, sin activación.
- Protocolo acotado con identificador de sesión y secuencia crecientes. Una
  sesión retirada/caducada no reaparece por heartbeats antiguos; datos inválidos
  finalizan la prueba. Límites independientes por sesión (~5 min), lease (~10 s)
  y cliente (~15 min). El cambio de escena o fallo UI mantiene la retirada final.
- Panel nuevo con Mostrar, Caminar, Sentarse, Quieta, Retirar y Finalizar prueba;
  finalizar/cerrar solicita limpieza definitiva sin esperar al límite. Inicio manual,
  comprobación del log propio y acuse de la sesión nueva (no basta un log antiguo),
  verificación de bytes y escritura atómica por FTP.
  No sobrescribe sesiones sustituidas, archivos desconocidos ni temporales;
  no envía payloads, activa autoarranque o cambia el cliente Windows/Linux.
- Validación: 1.050 pruebas Python, tests C del motor real de sesiones con
  990.000 inicios/retiradas, replay, caducidad y límites; compilación OpenOrbis
  y cargador PIE. Un solo envío v10 confirmó dos sesiones en el hilo UI y
  limpieza definitiva de todos los recursos gráficos propios sin excepción
  gestionada. El dueño no estaba mirando: validación visual y confirmación
  física posterior de estabilidad pendientes para v10. Repetición v11 con el
  mismo motor y rutas/logs/marcas independientes, comprobadas en tests C:
  dos sesiones y limpieza completas con una sola carga. El dueño confirmó las
  dos apariciones, retirada final y menú/mando normales, sin recargar v10.
  Sigue limitado al menú sin juegos, sin detector fiable de foreground ni Viajar.

### Añadido — Sesión PS4 con movimiento, poses y retirada controlada — 2026-10-13

- Cliente experimental v9 con desplazamiento acotado en dos ejes, fotogramas
  derecha/izquierda y poses sentada/quieta. Diez imágenes precargadas dentro
  del gestor propio de 256 KiB; se conservan foco y respuesta táctil desactivados.
- Panel en PC para Caminar, Sentarse, Quieta y Retirar. Solo escribe órdenes
  limitadas por FTP en el archivo propio, sin cargar payloads/instalar plugins.
  Secuencia creciente, formato acotado, verificación y reemplazo atómico;
  archivos desconocidos/temporales interrumpidos se conservan.
- Lease renovable con retirada si falta señal, llega Stop, el control es inválido
  o cambia la escena raíz. Máximo experimental cinco minutos, sin autoarranque,
  integración Viajar o reinicio de una instancia terminada. No se declara
  detección de juegos en primer plano; pruebas limitadas a menú sin juegos.
- Prueba física de un minuto superada: caminar→sentarse→quieta→caminar→Stop,
  retirada y liberación de diez imágenes/gestor completas sin excepción.
  El dueño confirmó visualmente todos los estados y menú/mando normales;
  diagnóstico y binarios enviados conservados privados, sin reenvíos.
- Validación: 968 pruebas Python, C de protocolo y 300.000 pasos de movimiento,
  test C de la implementación real de lease con kernel simulado (replay,
  ausencia, invalidación, caducidad y Stop), compilación OpenOrbis/PIE.
  Reanudación, permanencia y cliente completo siguen pendientes.

### Mejorado — Prueba visual PS4 ampliada y tiempo para observar — 2026-10-13

- v7 registró 90 cambios de imagen en callbacks del hilo UI, retirada y limpieza
  completas sin excepción; el dueño confirmó estabilidad del mando pero no
  llegó a observar la pantalla. No se afirma que la animación visual esté validada.
- v8: un minuto / 360 slots, una sola actualización pendiente, misma
  memoria propia y limpieza. Escalado AspectInside verificado para ampliar los
  frames al área 192×240 sin modificar píxeles ni deformar su proporción.
- Nuevo perfil, artefactos/rutas/logs independientes, sin autoarranque/reintentos,
  con confirmación de que el dueño está frente a la PS4 antes de enviar.
  Compilación OpenOrbis/PIE y 75 pruebas de assets/contratos correctas; no se
  fuerza el ciclo gráfico global ni se prueban juegos.
- Validación completa: 920 pruebas Python correctas. Prueba v8 enviada una vez,
  360 cambios registrados y limpieza completa sin excepción/avisos de imagen
  pendiente. El dueño confirmó **Arfoxia visible, ampliada y animada**, retirada
  al final y menú/mando normales. Solo se valida la prueba temporal caminando
  en el sitio; desplazamiento, interacción y cliente persistente siguen pendientes.

### Corregido — Fotogramas PS4 controlados sin depender del ciclo nativo — 2026-10-13

- El dueño confirmó que la variante nativa v6 no se animó, aunque se retiró y
  menú/mando siguieron normales. No se confunde Start/Stop correctos con avance
  visual. La dependencia del ciclo/tiempo UI no se fuerza ni se parchea.
- Preparada v7 con el ImageBox estático ya validado: cuatro fotogramas PMD
  precargados y cambios de imagen en callbacks verificados del hilo gráfico.
  Máximo 90 slots/15 segundos y un solo callback pendiente; se saltan slots
  atrasados, se para al fallar y los callbacks tardíos no acceden al UI retirado.
- Generador de assets con extracción de píxeles originales, dimensiones/SHA256
  y salida exclusiva. No modifica la hoja; cuatro imágenes suman 20 KiB RGBA.
  Limpieza detiene cambios y dispone cada imagen antes del gestor propio.
- Perfiles, rutas/logs y builds distintos, sin autoarranque ni cambios del sistema,
  juegos o transporte antiguo. Validación: 917 pruebas Python correctas (72 de
  assets/contratos sprite/despacho), build OpenOrbis/PIE y fixture host de 91
  callbacks acotados en Mono normal/full-AOT. Prueba física v7 pendiente.

### Añadido — Primera animación de Arfoxia en el menú PS4 — 2026-10-13

- El dueño confirmó que v5 apareció y desapareció en pantalla y que menú/mando
  siguen normales. La prueba inicial de dibujo era intencionadamente estática.
- Nueva variante experimental v6 con AnimationImageBox nativo UI2. Perfil
  offline verifica constructor/métodos propios de la clase animada, firmas
  y cuerpos AOT, además de exigir gestor propio y limpieza explícita.
- Reutiliza la hoja Walk existente sin modificaciones: cuatro fotogramas 32×40
  a 6 fps, caminando en el sitio, proporción preservada y presupuesto de 256 KiB.
  El motor del menú anima sin encolar callbacks por fotograma. Stop precede
  retirada y disposición del widget, imagen y gestor después de 15 segundos.
- Artefactos/perfil/rutas/logs separados y compilación explícita desactivada por
  defecto, sin autoarranque, cambios globales, reenvío de instancias anteriores
  o pruebas en juegos. Validación: 905 pruebas Python correctas (60 de contratos
  sprite/despacho), build OpenOrbis/PIE y comprobaciones C de ABI/GUID.
  v6 enviada una sola vez con menú/BinLoader confirmados: hoja 128×320,
  configuración, Start/Stop y limpieza completas sin excepción; diagnóstico
  bruto preservado. La animación visual aún necesita confirmación física independiente.

### Corregido — Limpieza explícita de la imagen temporal PS4 — 2026-10-13

- Prueba v4 ejecutada una sola vez: gestor propio 256 KiB, imagen 96×96,
  inserción, retirada y limpieza registradas sin excepción. El dueño confirmó
  menú y mando normales; no observó la pantalla, así que el dibujo sigue sin
  confirmación visual. Diagnóstico bruto conservado en almacenamiento privado.
- Detectado aviso al disponer el gestor con una imagen todavía no liberada.
  Preparada v5 que dispone explícitamente la imagen propia después del widget
  y antes de liberar raíces/gestor. Firma heredada exacta y cuerpo AOT validados,
  sin tocar imágenes/gestores globales o descargar módulos anteriores.
- Nuevos targets, perfil privado y rutas/logs independientes. Se mantienen
  consulta del hilo UI, widget pasivo, prueba breve, cuarentena y ausencia de
  autoarranque/reintentos. 895 pruebas Python correctas y compilación OpenOrbis/PIE
  verificadas. v5 enviada una sola vez con menú/BinLoader confirmados: inserción,
  retirada, disposición explícita de imagen y gestor completas, sin excepciones.
  El diagnóstico bruto no repite el aviso de imagen pendiente; se conserva privado.
  Confirmación visual y de estado posterior pendiente, sin afirmar dibujo visible
  ni habilitar integración persistente o pruebas en juegos.

### Añadido — Hilo gráfico PS4 validado y prueba de sprite temporal — 2026-10-13

- v2 ejecutada una sola vez en la consola: `CORE_IS_MAIN_THREAD 1`, sin
  excepción gestionada; el dueño confirmó menú y mando normales. Se mantienen
  las comprobaciones originales del sistema y la cuarentena del prototipo viejo.
- Perfil offline de métodos UI2 y experimento visual separado: escena/tamaño
  verificados, sprite sin foco ni respuesta táctil y retirada best-effort tras
  15 segundos. Worker de espera no dibuja; limpieza consulta nuevamente el
  hilo gráfico. Logs/marcas exclusivos, sin cargas/reintentos/autoarranque.
- Prueba v3 identifica por diagnóstico bruto el fallo de imagen: PNG decodificado
  correctamente, pero el gestor por defecto tiene presupuesto cero. Excepción
  capturada antes de crear el widget y limpieza completada; no hubo sprite visible.
- Preparada v4 con gestor de imágenes propio de 256 KiB y límite comprobado;
  no modifica gestores globales ni ignora sus límites. Construcción nativa y
  empaquetado PIE sin relocaciones verificados, prueba visual v4 pendiente.
- Pruebas propias para contratos/overloads, rechazo de cuerpos AOT ausentes,
  presupuesto y guardas pasivas. Fixture Mono normal/full-AOT verifica argumentos
  float/bool/string/referencia/uint y segundo callback desde worker adjunto/desadjunto.
  Validación: 892 pruebas Python correctas, build OpenOrbis y pruebas Mono
  normal/full-AOT; bibliotecas, perfiles, binarios y registros privados excluidos.
  No se afirma compatibilidad completa de renderizado ni se alteran juegos,
  plugins, firmware, cliente Windows, móvil o configuración de modelos/GPU.

### Añadido — Callback PS4 validado y consulta de propiedad del hilo — 2026-10-13

- Primera prueba limitada del reemplazo en la PS4: un solo envío, carga
  confirmada, Post retornó y el callback se ejecutó exactamente una vez,
  sin excepción gestionada. Diagnóstico de kernel guardado sin filtrar en
  almacenamiento privado. El dueño confirmó menú y mando normales, sin error.
- La identidad registrada coincidió con la del cargador; esto no se interpreta
  como identificación del hilo gráfico. Preparada variante v2 separada para
  consultar `Core.Runtime.Diagnostics.get_IsMainThread(): bool`, con contrato
  estático/AOT y comprobación GUID/MVID. No llama aserciones ni crea widgets.
- Fixture de host ampliado para invocar un método gestionado dentro del
  callback y desempaquetar su booleano; pruebas Mono normal/full-AOT correctas.
  Candidato v2 compilado, con perfil privado, rutas y logs exclusivos distintos.
- Prototipo antiguo permanece en cuarentena, sin autoarranque, hooks ni cambios
  de plugins/firmware/juegos. Esta prueba no demuestra renderizado de la mascota.
- Validación: 863 pruebas Python correctas (99 específicas PS4), compilación
  nativa y pruebas Mono normal/full-AOT. Contrato estático, rechazo de GUID/cuerpo
  inválidos y guardas de consulta sin dibujo. Prueba física v2 pendiente.

### Añadido — Reemplazo de diagnóstico PS4 y validación AOT aislada — 2026-10-12

- Inspector offline del layout ELF/AOT v140 observado, con límites, validación
  de cuerpos nativos y reconocimiento de métodos provistos por el runtime.
  Metadata ampliada con MVID acotado; generador de perfil exige contratos
  exactos y coincidencia GUID AOT/MVID. Perfil y bibliotecas quedan privados.
- Nueva sonda independiente de un solo callback, sin widgets/hooks/parches:
  valida proceso, firmware y GUID antes de resolver tokens. Checkpoints fsync,
  limpieza antes del envío y conservación del módulo/raíces GC después de
  encolar para evitar liberar código pendiente. No repite la búsqueda global
  de clases que se investigaba cuando falló ShellUI.
- Cargador nuevo de una sola ejecución y rutas separadas del PRX en cuarentena.
  Build normal desactivado, targets experimentales separados con perfil privado,
  sin autoarranque, envío automático ni cambios a los transportes bloqueados.
- Fixture propio de despacho Mono: callback nativo ejecutado exactamente una
  vez en otro hilo, en host normal y full-AOT sin JIT, usando un contenedor
  aislado. Mono 6.8 del host no equivale a PlayStation4 Mono 5.2 de la consola.
- Validación: 859 pruebas Python correctas (95 específicas PS4), 10 casos C de GUID,
  13 casos C de ABI, compilación Clang/LLD y empaquetado PIE de ambos cargadores.
  Desensamblado confirma retornos -4 de las versiones normales y ausencia de
  relocaciones en el candidato. No se ha enviado otro payload a la PS4 ni se
  afirma que el error en consola o el renderizado estén solucionados.

### Corregido — Investigación PS4 sin resolver clases en ShellUI — 2026-10-12

- Consola recuperada: el dueño confirmó regreso al menú y respuesta del mando.
  Investigación continuada por FTP de solo lectura y análisis local, sin nuevas
  cargas ni cambios de plugins, firmware, juegos o datos del usuario.
- Retirada la búsqueda indiscriminada de clases y métodos del callback nativo
  de ensamblados. Sonda reducida a inventario limitado con checkpoints fsync;
  conserva retorno inmediato de cuarentena y no se ha ejecutado en consola.
- Añadido inspector offline ECMA-335 sin Mono/red/dependencias externas:
  tipos, tokens, firmas, métodos estáticos/de instancia y ausencias explícitas.
  Límites de archivo/tablas/streams/firmas, rechazo de raíces ambiguas y firmas
  no soportadas sin inventar resultados. Pruebas con fixtures sintéticos propios.
- Verificadas bibliotecas privadas de la PS4: Application, UI2.Widget/Panel/
  ImageBox, UISynchronizationContext.Post y LayerManager.FindContainerSceneByPath.
  Corregidas suposiciones de namespaces/firmas de la referencia; los recursos
  Sony e informes privados no se incluyen en la publicación.
- Cuarentena reforzada en APIs FTP directas de staging y verificación, antes de
  operaciones que puedan escribir/renombrar; pruebas de rechazo sin contactar FTP.
- No se atribuye el crash a una llamada concreta sin backtrace. Firmas offline
  y pruebas de host no equivalen a renderizado PS4; falta validar un callback
  AOT y despacho UI compatible antes de una nueva prueba visual.
- Validación: 53 pruebas específicas PS4 y 817 pruebas Python totales correctas;
  13 casos C de ABI y compilación Clang/LLD/OpenOrbis correctos. Comparación
  independiente con dnfile de 761 contratos de métodos en bibliotecas privadas.
  Desensamblado confirma que el PRX conserva el retorno -4 de cuarentena.

### Corregido — Cargador de diagnóstico PS4 — 2026-10-12

- Prueba real: GoldHEN recibió y lanzó el BIN; el registro de kernel confirmó
  fallo de lectura en `0x1520`, la variable `libKernelHandle` del SDK. El enlace
  ET_EXEC había transformado una referencia PIC en dirección absoluta. El fallo
  ocurrió antes de cargar el PRX en ShellUI; no hubo diagnóstico Mono ni mascota.
- Enlace corregido a PIE sin intérprete dinámico, con desensamblado comprobado
  y sin relocaciones pendientes. Empaquetador de BIN rechaza ELF no trasladable,
  imports, relocaciones y solapamientos, limita tamaño y materializa BSS a cero.
- Registro intenta ruta nativa `/user/data/Arfoxia/` y fallback `/data/`. Errores
  del transporte con salida clara y sin reenvíos automáticos; pruebas de envío
  de una sola conexión y ausencia de reintentos ante puerto cerrado.
- Entrada del SDK ajustada a syscall indirecto. Confirmado en consola que la
  firma exacta de SDK 1.00 llega como `RAW 256 CARRY 1`; compatibilidad limitada
  a esa versión/comando, sin convertir otros errores en éxitos. Pruebas C puras
  del ABI sin ejecutar syscalls, compilación y revisión del BIN/PRX reales.
- La sonda se ejecutó dentro de `SceShellUI`, confirmó firmware 12.52 y registró
  ensamblados, pero falló en Mono antes de terminar; el dueño confirmó CE-36329-3.
  No está demostrada la llamada concreta que falla, ni hay renderizado funcional.
- Prototipo puesto en cuarentena: staging/envío bloqueados antes de cualquier
  conexión, sin override CLI; entradas nativas BIN/PRX también deshabilitadas.
  Las pruebas de transporte usan sockets simulados y verifican ese bloqueo.
  Logs/archivos anteriores propios conservados; sin modificar plugins, juegos,
  firmware, datos del usuario ni presencia Windows. No se aplican actualizaciones
  ni restablecimiento de la PS4 para resolver un fallo de esta prueba.
- Archivo exacto que falló en la consola renombrado de forma recuperable a
  `arfoxia_probe.failed.disabled`, con SHA256 verificado y sin borrar logs ni
  respaldos; ya no existe la ruta que intentaban cargar los BIN anteriores.
- Validación final: 793 pruebas Python correctas, 13 casos C puros de ABI y
  compilación nativa; desensamblado confirma retorno inmediato de cuarentena
  en BIN/PRX. Estas pruebas no demuestran compatibilidad gráfica PS4.

### Añadido — Base de investigación nativa PS4/ShellUI — 2026-10-12

- Sonda propia PRX de metadata Mono/PUI, limitada a `SceShellUI` y GoldHEN SDK
  1.00; registra versión real y firmas de clases, con log acotado. Sin offsets
  de firmware, hooks, parches de hilo principal ni modificación de plugins.
- Cargador BinLoader de una sola ejecución, ruta propia y comprobación explícita
  del syscall/handle; no confunde el envío con una mascota visible.
- Transporte manual FTP con comprobación byte a byte antes de la carga, límite
  de tamaños, rechazo de sobrescrituras/reintentos ciegos y estado de solo lectura.
  Se evita el ping vacío del cargador y el auto-descifrado `.prx` de GoldHEN
  durante la verificación. Sin contraseñas ni configuración persistente nueva.
- Compilación real de PRX y payload con Clang/LLD 18/OpenOrbis y SDK público,
  en contenedor rootless sobre Bazzite; no se instalan capas ni se mueve la IA.
  Once pruebas automatizadas de transporte correctas; suite Python completa:
  775 pruebas correctas.
- Prueba en consola pendiente: PRX subido y verificado en la carpeta propia;
  no se envió el payload porque BinLoader dejó de escuchar tras la comprobación
  TCP. Requiere reactivación manual. Renderizador/mascota PS4 todavía no
  implementados ni registrados como destino de paseo operativo.

### Corregido y ampliado — Paseo en Bazzite — 2026-10-12

- Arrastre estable en Wayland: superficie transparente fija, coordenadas
  lógicas, ancla de pies y pausa de animación durante el gesto. Un arrastre
  que vuelve al punto inicial ya no se interpreta como acariciar.
  El menú se ancla al clic en esa misma superficie, sin coordenadas globales.
- Menú Linux ampliado con dormir/despertar, sentarse/reanudar, limón, cama
  independiente, expresiones, sonidos, estado, captura local y regreso manual
  al PC. Posiciones de mascota/objetos y sonido persistentes en Linux;
  se reutilizan recursos originales sin copiar modelos ni credenciales del dueño.
- Solo las zonas de mascota/objetos reciben entrada; redibujado por daño local,
  sin apropiarse del teclado. Interacciones se envían sin esperar el heartbeat.
- Juego del limón con ida, recogida y regreso, interrumpible al arrastrar y
  respetando sueño/sentado. Destinos acotados a la superficie real de la mascota.
- PS4: diagnóstico de conexión y FTP de solo lectura para la prueba pedida en
  el menú del SO. Sin prueba gráfica: falta un renderizador ShellUI compatible
  con 12.52. No se cargan payloads de otra versión ni se alteran plugins/juegos.
- Validación: 764 pruebas Python correctas; comprobación adicional en GTK real
  sobre KDE Wayland de arrastre, objetos independientes, ida/regreso del limón,
  posiciones persistentes y menú anclado al clic, con capturas revisadas. Los
  gestos de esa prueba se enviaron a los callbacks GTK, no desde un ratón físico.


### Añadido — Paseo de Arfoxia a Linux — 2026-10-12

- Cliente ligero GTK3 para Bazzite/KDE Wayland: sprites originales, expresiones,
  movimiento en ocho direcciones, arrastre e interacciones, con Layer Shell
  OVERLAY y sin apropiarse del teclado. IA, GPU, memoria y chats permanecen
  en el PC; no se instala otro Ollama ni se migra el modelo.
- Control Paseo entre dispositivos en mascota y bandeja, llegada confirmada
  tras dibujar, regreso manual y recuperación por pérdida de conexión.
  Túnel inverso SSH exclusivamente loopback, huellas estrictas y claves.
- Recuperación del túnel propio tras un cierre forzado, comprobando PID, fecha
  de creación y línea de comando exacta; no se terminan conexiones ajenas.
- Permiso independiente restringido a mascota, DPAPI en Windows y fichero
  privado en Linux; sin acceso a herramientas, chats o archivos del dueño.
  Instalador de usuario, sin root ni cambios al sistema inmutable de Bazzite.
- PS4/GoldHEN: se documenta la limitación real del overlay universal de juegos
  y menú. No se instala un PRX no validado ni se altera plugins.ini/firmware.
- Pruebas de llegada, timeout, regreso, credenciales, aislamiento API y comandos
  SSH; validación adicional del cliente en la sesión real del PC Linux.
- Validación: 750 pruebas Python correctas; cliente real dibujando en KDE,
  captura de escritorio y superposición sobre una ventana de prueba a pantalla
  completa. Regreso manual y por parada del servicio comprobados. Esto no
  equivale a probar todos los juegos ni el modo Gamescope de Bazzite.

### Corregido — Interfaz de iOS en Expo Go — 2026-10-11

- Las ventanas nativas disponen de su propio SafeAreaProvider/SafeAreaView:
  la jerarquía nativa de un Modal de iOS no hereda el proveedor de la pantalla
  principal. Se protegen los cuatro bordes, incluida la barra de estado, la
  zona del notch/Dynamic Island y el indicador de inicio, sin alturas fijas
  ni métricas de una ventana anterior.
- Componente SafeModal reutilizado por Visor, historial de conversaciones,
  renombrado, imágenes/capturas y el panel de Moonlight. Se mantienen las
  presentaciones de pantalla completa/transparentes y los botones de cierre.
- Título del proyecto separado de Recargar/Cerrar; botones con ajuste de línea
  y títulos largos contenidos para no empujar otros controles. La WebView no
  añade un segundo margen automático sobre el área segura de la ventana.
- Pantalla principal protegida también en los laterales; se sustituye el
  margen fijo de 52 puntos de las capturas por margen normal más insets nativos.
- Pruebas de regresión de la jerarquía de las cinco ventanas emergentes, bordes,
  medición al reabrir, distribución de cabecera y ajustes de WebView. Validación
  de TypeScript y exportación iOS; confirmación visual final en el iPhone por
  el propietario, sin simular que se ha realizado desde el PC.
- Validación: 65 pruebas móviles correctas, TypeScript sin errores y bundle
  iOS generado. Expo/Metro sigue sirviendo el proyecto actualizado en el mismo
  host/puerto; no se cambia el emparejamiento, el modelo ni los archivos 3D.

### Añadido — Visualizador de proyectos en Expo Go — 2026-10-11

- Nueva pestaña Visor, listado de proyectos/archivos y WebView nativa con
  Recargar/Cerrar. HTML y Three.js interactivos, imágenes, PDF de iOS y lectura
  de texto/código. Se conserva el chat activo y los trabajos del PC.
- Botones Ver resultado automáticos tras herramientas relacionadas con archivos
  reales; recuperación de resultados de mensajes antiguos sin reejecutar
  comandos. Prompt de Arfoxia orientado a entregas HTML con recursos relativos,
  sin enlaces localhost inventados ni falsas comprobaciones visuales.
- API privada de catálogo y vistas con permisos aleatorios de 30 minutos,
  limitados a recursos del proyecto. Sin clave principal en WebView, cookies
  compartidas, acceso a archivos del iPhone ni puente a herramientas del PC.
  CSP aislada, CDN permitidos, rechazo de escapes, enlaces/uniones/enlaces duros,
  archivos privados y carpetas generadas. Sin exposición pública/Funnel.
- Aviso visible de errores JavaScript/carga, sin reescribir los archivos fuente.
  Prueba visual real por Tailscale del proyecto 3D, pausa, día/noche, tamaño móvil,
  módulos/CSS locales y error controlado. Se detectó y corrigió localmente una
  función usada antes de inicializarse, conservando copia previa privada.
- WebView 13.16.1 y parches compatibles recomendados para SDK 57. Actualización
  de shell-quote que elimina el aviso crítico previo; quedan 26 avisos npm
  transitivos (9 moderados/17 altos), sin hallazgos en WebView ni cambios mayores
  forzados. Dependencias generadas y proyectos personales no se publican.
- Pruebas automatizadas y prueba real con Dual: lectura correcta, tarea
  completada en el mismo chat y vista asociada. Documentación de formatos,
  permisos y límites en docs/PROJECT_VIEWER.md; pendiente validación en iPhone
  por el propietario, sin presentarla como ya realizada.
- Validación final: 733 pruebas Python, 59 pruebas móviles, TypeScript sin
  errores, exportación iOS correcta y 21/21 comprobaciones de Expo Doctor.

### Añadido — Carpeta de proyectos predeterminada — 2026-10-11

- Carpeta local persistente `workspace_directory`, por defecto `Arfoxia` dentro
  de la carpeta del usuario (en este PC `C:\Users\Iago\Arfoxia`). Se crea si falta
  y se conserva una ruta personalizada al migrar configuraciones existentes.
- El modelo recibe la ubicación decidida por el propietario y puede crear
  subcarpetas descriptivas por proyecto sin preguntar de nuevo dónde guardarlo;
  debe consultar nombres libres y continuar los proyectos sin sobrescribirlos.
- Archivos, lectura y búsqueda resuelven rutas relativas dentro de la carpeta
  base. Python/PowerShell usan esa base cuando se omite `working_directory`,
  fijada antes de la autorización. No se cambia el cwd global de Arfoxia/Expo.
- Las rutas relativas no pueden escapar mediante `..`, unidades parciales ni
  enlaces hacia fuera. Se mantienen contraseñas/permisos locales, validaciones
  de rutas explícitas, archivos del programa protegidos y control de sobrescritura.
  La ubicación predeterminada no se presenta como sandbox de comandos.
- Pruebas de migración, prompt, subcarpetas, lectura/escritura relativa, cwd,
  autorización, escape de rutas/enlaces y proyecto continuo en el mismo chat.
- Validación: 700 pruebas Python correctas y prueba real con el perfil Dual
  conservado. Creó una subcarpeta en la base sin preguntar la ruta, recuperó
  llamadas de archivo inválidas mediante PowerShell con el cwd correcto y
  comprobó el archivo con read_file antes de cerrar. La comprobación acepta
  texto UTF-8 con BOM de Windows PowerShell, como la herramienta de lectura;
  los informes y archivos de prueba permanecen únicamente en el PC.

### Añadido — Trabajo continuo — 2026-10-11

- Motor de tareas en segundo plano para PC, Expo Go y web, en el mismo chat,
  con estado/progreso compartidos y botón Detener trabajo. El móvil consulta
  con peticiones cortas: cerrar Expo Go o perder conexión no cancela al PC.
- Cierre explícito con resumen y comprobación real posterior a las escrituras;
  las promesas no cuentan como tareas terminadas. Preguntas importantes con
  motivo concreto, sin el habitual «¿quieres que siga?»; respuestas habituales
  retoman el objetivo pendiente en el mismo chat.
- Se supera el antiguo límite de seis rondas conservando el objetivo y grupos
  recientes de herramientas. Guardas de tres pasos idénticos/sin progreso,
  escritura duplicada y emergencia a dos horas/240 llamadas: nunca se informa
  éxito al activarse una guarda. Máximo cuatro trabajos activos/en cola.
- Identidad idempotente, progreso privado persistente sin código/credenciales,
  cancelación cooperativa y recuperación de resultados guardados. Tras reinicio
  se marca la interrupción, sin repetir órdenes automáticamente. Un registro
  dañado se conserva y bloquea nuevos encargos hasta revisarlo.
- API autenticada de tareas y consulta/detención; contrato síncrono anterior
  mantenido. No se amplían permisos ni se habilita ejecución del PC desde una
  búsqueda web/adjunto. Se mantiene el modelo elegido, sin descargarlo por una
  generación cancelada ni hacer fallback automático en trabajo continuo.
- Pruebas de más de seis rondas, comprobación posterior, promesas, permisos,
  decisiones, cancelación durante generación/herramienta, límites, corrupción,
  deduplicación y reinicio. TypeScript comprueba los clientes y prueba el sondeo
  sin reenvíos. Revisión de caché web 11 para cargar la interfaz nueva.
- La prueba con el modelo local detectó y corrigió el enrutamiento de
  «comprueba con calculate»: ya no fuerza una búsqueda web. Un fallo de
  herramienta invalida la comprobación anterior y exige verificar de nuevo,
  evitando cerrar con éxito después de una acción fallida. «Hazme», «créame»,
  «necesito que» y encargos de configuración también activan la continuidad.
- Validación real en Normal (Qwen 3.5 9B): dos llamadas correctas a calculate
  para obtener 60 y 12, cierre explícito y petición duplicada sin duplicar
  ejecución, en el mismo chat. Se conserva el informe del intento inicial
  fallido y el del reintento corregido únicamente en el PC, fuera del repositorio.
- Recuperación web instalada una sola vez al iniciar, también tras recargar
  la página sin enviar otro mensaje. El PC bloquea y libera el editor también
  si la tarea se inició desde el móvil. Validación: 687 pruebas Python, 55 pruebas
  móviles, TypeScript y sintaxis JavaScript correctos.

### Corregido — 2026-10-11

- Recuperación de generaciones Dual vacías o atascadas en razonamiento: se
  observa el flujo nativo y se reintenta una sola vez sin razonamiento cuando
  no hay salida ni herramientas tras 8 000 caracteres internos o 120 segundos.
  El modo extra high sigue siendo el predeterminado; la recuperación solo
  afecta a la ejecución bloqueada y sus rondas de herramientas.
- El reintento mantiene modelo, contexto, opciones de GPU y residencia
  indefinida. No ejecuta acciones dos veces, no descarga Ollama ni cambia
  permisos; el chat registra que hubo recuperación sin exponer razonamiento.
- Un flujo interrumpido o malformado no puede ejecutar llamadas parciales.
  Pruebas de agregación de fragmentos, recuperación finita, conversación única
  y conservación de opciones/permisos.
- El plazo también cubre servidores que no envían fragmentos mientras preparan
  una llamada grande. Se desactiva al recibir texto visible o herramientas;
  el flujo recuperado conserva el motivo hasta la respuesta final.
- El harness registra las correcciones como iteraciones en el mismo chat,
  con informes separados y el ID guardado antes de cada petición larga.
- Las instrucciones de programación piden guardar primero una versión mínima
  ejecutable y ampliarla en escrituras pequeñas, evitando proyectos enteros
  que agotan la generación antes de crear el primer archivo.
- El benchmark detectó además que los scripts extensos rechazados llenaban el
  contexto de 32 768 tokens. Su contenido se resume únicamente en el historial
  de llamadas ya procesadas; la herramienta recibe siempre los argumentos
  completos y los archivos no se recortan. El modelo puede releer los archivos
  reales. Un cierre vacío tras herramientas se informa como tarea incompleta.
- La carpeta del benchmark debe estar fuera del programa, protegido por la
  herramienta de archivos. Se corrigen el harness y su documentación en lugar
  de permitir al modelo modificar Arfoxia. Se pide un cierre visible explícito
  cuando terminan las herramientas, sin más llamadas ni éxito inventado.
  Ese cierre conserva el orden nativo de Qwen: un único mensaje de sistema,
  sin insertar nuevas instrucciones de sistema entre resultados de herramientas.
  Si ese cierre todavía usa razonamiento extra high, también tiene el plazo de
  recuperación por falta de progreso, aunque ya no permita llamadas nuevas.
- «Verifica el archivo», búsquedas en rutas locales y menciones a herramientas
  de programación ya no fuerzan una consulta web ni ocultan las herramientas
  de archivos. Un tema web anterior no puede sustituir una nueva tarea local.
  Estas tareas usan un conjunto local acotado, sin búsqueda/lectura web; las
  peticiones explícitas de documentación en Internet conservan su búsqueda.
- El reto detectó un comando PowerShell demasiado largo: se mantiene su límite
  seguro y el error indica usar write_text/append_text para archivos extensos,
  en lugar de repetir un comando que Windows no puede aceptar.
- La misma guía se aplica a Python demasiado extenso. Ambos rechazos mantienen
  sus límites y confirman que no se ejecutó el contenido; el harness conserva
  también un ID de petición único para evitar duplicados al recuperar resultados.
- La ejecución comprueba también el tamaño UTF-16 de la línea codificada antes
  de crear un proceso, evitando el error de Windows por longitud aun cuando el
  texto original no supera 16 000 caracteres. No se cambian políticas del sistema.
- Los errores de Python conservan la excepción y las líneas útiles sin volcar
  el transporte Base64 ni miles de indicadores de columna al contexto del modelo.
  search_files admite también un único archivo explícito sin recorrer sus vecinos;
  conserva límites de tamaño, resultados y exclusión de binarios.
- Una orden positiva explícita «Lee C:\\...archivo» que el modelo conteste
  solo con una promesa ejecuta esa lectura concreta y continúa con el contenido
  real. Es una recuperación de solo lectura: no inventa rutas, no escribe ni
  ejecuta código automáticamente, y no se activa por adjuntos o negaciones.

### Añadido — 2026-10-11

- Resultado final guiado del jardín: HTML real creado por Qwen 27B/Dual, carga
  sin errores, entidades animadas, pausa, cámara/zoom, ciclo día/noche y controles
  a 390 × 844 comprobados en Chromium. Se registra como funcionamiento básico
  iterativo, no one-shot ni puntuación oficial; incluye limitaciones visuales y
  dos defectos residuales del artefacto, sin corregirlo manualmente ni ocultarlos.
  La última fase tardó 358,91 s con siete de ocho llamadas correctas. Suite final
  de las correcciones de Arfoxia: 654 pruebas aprobadas, una advertencia.
- Seis herramientas útiles para trabajo local y programación: listar carpetas,
  leer texto con números de línea, buscar texto en un árbol de trabajo acotado,
  calculadora sin ejecución arbitraria, Python con salida/tiempo limitados y
  lectura de páginas públicas con TLS, IP fijada y filtros de redirecciones.
- Flujos de hasta seis rondas y 24 llamadas para crear, comprobar y corregir
  archivos dentro del mismo chat. Mantienen permisos locales, autenticación,
  protección de adjuntos y límites; Python sigue la política de PowerShell.
- Script reproducible del reto de programación del jardín japonés 3D mediante
  el modelo y herramientas reales de Arfoxia, con carpeta aislada y resultados
  locales. No cambia ni descarga modelos; no asigna puntuaciones oficiales.
- Pruebas de lectura, límites numéricos, Python desactivado, redacción de código,
  páginas públicas/redirecciones privadas, autorización en rondas posteriores,
  continuidad de conversaciones y límite de rondas.
- Resultado real del jardín japonés con Dual/27B: 896,17 s, 16 384 tokens,
  18,43 tokens/s de generación, ninguna llamada ni archivo creado. Se documenta
  como reto no superado, sin atribuir una puntuación oficial ni esconder el
  aviso de VRAM secundaria. Las generaciones vacías ya no simulan un saludo
  satisfactorio: informan que la tarea no se completó.
- Las seis herramientas nuevas se validaron por la API real; una prueba nativa
  con Qwen/Dual invocó `calculate` y confirmó el resultado en 15,06 s. Suite
  completa: 616 pruebas correctas. El servidor Dual se conservó durante ambas
  recargas de interfaz, sin descargar el modelo residente.

### Corregido — 2026-10-10

- Fallos intermitentes de búsqueda: reintentos acotados con motores independientes
  cuando la selección automática de DDGS falla, queda vacía o agota su tiempo.
  La consulta, idioma, tipo de búsqueda y filtros temporales se conservan.
- Diagnóstico por consulta: diferencia errores del proveedor, resultados vacíos,
  filtrado por fechas y enlaces que no pudieron verificarse. Las investigaciones
  conservan resultados parciales y no exponen detalles privados de excepciones.
- Arfoxia recibe el diagnóstico real y la descripción de DDGS como búsqueda en
  índices públicos, sin API key. Se le indica que un intento fallido no demuestra
  una caída permanente; no debe inventar causas de red, claves o configuración.
- Las consultas conversacionales largas eliminan introducciones y peticiones de
  formato, conservando tema y fechas. Sigue activa la comprobación de enlaces y
  el rechazo de URLs privadas, retiradas o no verificadas.
- Regresiones de recuperación, límites de espera, noticias fechadas, protección
  de excepciones y transmisión del diagnóstico a las herramientas. Pruebas reales
  de texto e investigación con enlaces verificados, sin crear chats de prueba.

### Añadido — 2026-10-04

- Paseos de Arfoxia en ocho direcciones: arriba, abajo, laterales y diagonales,
  con la fila de sprites orientada al desplazamiento y velocidad diagonal
  normalizada. Trayectos cortos dentro del monitor actual, con margen para
  saltos/gestos, comprobación de obstáculos y parada ante Eevee o los bordes.
- Ocho gestos en el menú contextual «Expresiones»: curiosidad, saludo, cola
  contenta, saltito, estiramiento, respiración, pose y giro. Reutilizan las
  animaciones PMD incluidas; los gestos cortos se repiten brevemente para verse.
- Más variedad automática cada 12–22 segundos, sin repetir el último gesto y
  con reacciones tranquilas cuando tiene hambre o poca energía. Se mantienen
  el modo sentado, sueño, arrastre, comida y las rutas horizontales del limón.
- Pruebas de orientación, destinos 2D, velocidad, obstáculos, monitores con
  coordenadas negativas, expresiones, descanso y compatibilidad con el limón;
  revisión visual de los sprites existentes en las ocho direcciones.
- Los temporizadores de paseo, comportamiento y animación se detienen al
  cerrar la mascota, evitando llamadas a una base de datos ya cerrada.

### Corregido — 2026-10-02

- Enter y Enter numérico envían una sola vez al chat seleccionado. Se desactiva
  el botón predeterminado implícito de Qt que también pulsaba «+ Nueva» al enviar;
  la creación sigue disponible únicamente mediante la acción manual.
- Las imágenes adjuntas ahora se muestran como miniaturas dentro del chat de PC,
  antes de recibir respuesta y al cargar mensajes guardados. Los adjuntos se
  resuelven por identificador y conversación; no se habilitan imágenes remotas
  ni rutas locales procedentes del texto del modelo.
- Miniaturas con límites de tamaño, proporción y orientación conservadas;
  los archivos ausentes o dañados conservan su nombre sin romper el historial.
  Previsualizar no consume el adjunto destinado al modelo. Al copiar una imagen
  del historial se incluye su nombre, no una referencia interna inservible.
- Regresión reproducida con pulsaciones reales de Enter, prueba de creación
  manual, aislamiento entre chats, almacenamiento real, copiado y formatos
  inválidos; comprobación visual de las imágenes en la conversación.

### Añadido — 2026-10-02

- Botón «Activar Dual» junto a Potencia en la cabecera del chat de PC, conectado
  al selector Dual existente: carga manual en ambas GPU con las mismas
  comprobaciones de juego, instalación y VRAM. No cambia los límites ni la
  permanencia del modelo en memoria.
- Indicadores «Cargando Dual…» y «Dual activo», bloqueo de cambios simultáneos
  y actualización del estado al cambiar desde otros controles. El botón
  «Volver a Normal» permite salir de Dual; los errores se muestran sin crear chats.
- Pruebas del botón, doble clic, regreso a Normal, errores y sincronización
  del modo; comprobación visual de los tres controles en la cabecera.

## [0.15.1] - 2026-09-26

### Corregido

- Fórmulas LaTeX visibles como texto en «Hablar con Arfoxia» (PC): renderizado
  local de raíces, fracciones, exponentes, operadores y resultados enmarcados
  `\boxed{...}` de nivel superior, también dentro de tablas y chats antiguos.
  Admite delimitadores `$...$`, `$$...$$`, `\(...\)` y `\[...\]`.
- El portapapeles recupera el LaTeX original; no se modifica el historial.
  Código, importes monetarios y nombres de adjuntos conservan su formato.
- Recursos matemáticos generados en memoria con Matplotlib, sin procesos TeX,
  descargas ni acceso a imágenes externas. Límites de tamaño, complejidad y
  fórmulas por mensaje; caché acotada y texto de respaldo para sintaxis no
  compatible. No se habilita HTML ni se altera el visor de Expo Go.
- Pruebas de regresión de la captura original, tablas, copiado, delimitadores,
  código literal, entradas inválidas, límites y seguridad de recursos. Revisión
  visual de barras de raíces y escalado suave según los píxeles de la pantalla.

## [0.15.0] - 2026-09-25

### Corregido

- Acceso de Expo Go por Tailscale cuando Windows clasifica la VPN como privada
  y las reglas existentes de Node.js solo admiten redes públicas. Nuevo script
  idempotente `configure_expo_firewall.ps1`: TCP 8081, ejecutable Node.js exacto,
  interfaz Tailscale y rangos privados de la VPN; no desactiva el firewall ni
  modifica otras reglas. Incluye simulación `-WhatIf` y retirada `-Disable`.
- Guía de diagnóstico del tiempo agotado sin borrar el emparejamiento móvil.

### Añadido

- Modo manual «Quedarse sentado (sin dormir)» en el menú de Arfoxia, la bandeja
  de Windows y Expo Go. Detiene paseos, acercamientos a Eevee y juegos físicos
  activos; mantiene a Arfoxia sentado y despierto incluso con energía baja.
- Órdenes de chat «siéntate», «quédate sentado mientras juego» y «vuelve a
  pasear», ejecutadas directamente sin cargar ni consultar el modelo.
- Estado sentado persistente en SQLite y compartido entre PC/móvil. Descansa
  despierto recuperando energía lentamente; no cambia modelos ni gestión de GPU.
  Comer, acariciar o conversar conservan el modo; jugar, dormir o «Volver a
  pasear» lo desactivan. Se puede seguir arrastrando sin dormirse al pasar por la cama.
- Pruebas de persistencia, compatibilidad con estados antiguos, API autenticada,
  órdenes explícitas sin Ollama, energía baja, animaciones, comida y limón.

## [0.14.1] - 2026-09-18

### Corregido

- El filtro de fuentes conserva literalmente bloques y fragmentos de código
  CommonMark, incluidos imports HTTPS, sangría, cercas anidadas y saltos de línea.
  Las citas fuera del código siguen limitadas a destinos comprobados o escritos
  por el usuario; no se ejecuta ni se abre automáticamente el código mostrado.
- Los enlaces verificados con paréntesis equilibrados ya no se recortan; los
  resultados que redirigen al mismo artículo se muestran una sola vez.
- «Vuelve a intentarlo», «los enlaces no funcionan» y seguimientos sobre máximas
  y mínimas retoman el tema del mismo chat y consultan fuentes de nuevo. Se
  eliminan saludos y relleno de la consulta; no se buscan literalmente las
  frases de reintento ni se recuperan temas de otro chat.
- Los resultados recuerdan al modelo que una página accesible y un extracto
  indexado no garantizan actualidad ni justifican inventar datos meteorológicos.
- En Windows, tablas/listas/código no contaminan el formato del siguiente
  mensaje; los enlaces tienen contraste sobre el fondo oscuro.
- En Expo Go, código monoespaciado seleccionable, desplazamiento horizontal y
  botón Copiar; las cercas de código largas no se confunden con tablas.

### Pruebas

- Regresiones de código literal, enlaces, contenedores Markdown, contexto de
  búsquedas, redirecciones y consultas meteorológicas encadenadas; comprobación
  Qt, pruebas móviles y exportación iOS de Expo. Los historiales existentes no
  se reescriben: el código ya dañado debe regenerarse.

## [0.14.0] - 2026-09-17

### Cambiado

- Modo Dual Qwen3.8 27B en Extra High (`think: high` en Ollama 0.34, equivalente
  oficial a `xhigh`), muestreo recomendado y hasta 16384 tokens de generación.
- Vigilancia compartida de límites cada 20 segundos, con avisos en PC y Expo Go;
  no descarga automática por juego, telemetría, timeout o error de respuesta.
- Residencia indefinida y recuperación del servidor propio tras reiniciar/cerrar
  la interfaz; descarga mediante Liberar VRAM o cambio manual de perfil. Una
  carga inicial inválida se revierte y los cierres de Windows/driver no son evitables.
- PC y móvil muestran Extra High, descarga manual y política privada de acciones.
  El plazo de respuesta Dual aumenta a 30 minutos para razonamiento prolongado.

### Añadido

- Política local opcional para ejecutar acciones sin contraseña de Arfoxia,
  sin retirar el token de emparejamiento ni Tailscale privado.
- Herramienta PowerShell opcional para tareas del PC, con validación, salida
  acotada, plazo máximo y redacción del script en auditoría.
- Inicio como administrador solicitado por el propietario: instalador mediante
  UAC y tarea interactiva `Highest`, sin guardar contraseñas ni desactivar UAC;
  estado real de elevación en PC y móvil y retirada reversible del inicio elevado.
- Valores seguros por defecto en el repositorio (contraseña activa, PowerShell
  y administrador desactivados); el perfil privado se activa solo localmente.
- Pruebas de residencia, muestreo, razonamiento, recuperación de procesos,
  autenticación, permisos, comandos Unicode, salida limitada, timeout y elevación.
- Verificación real: Arfoxia y su herramienta ejecutan como administrador; las
  peticiones sin Bearer siguen devolviendo 401. Qwen3.8 acepta Extra High y
  propone una llamada válida; mantiene los mismos procesos/modelo al reiniciar.

## [0.13.0] - 2026-09-14

### Añadido

- Modo manual **Dual · Qwen3.8 27B** en el gestor de GPU de Windows y Expo Go,
  manteniendo los perfiles Normal, Potencia y Ligero existentes.
- Servidor Ollama privado en loopback (11436), separado de los modos anteriores,
  que usa ambas GPU por UUID con reparto de capas 86:14, Q4_K_M, contexto 32K,
  Flash Attention, caché KV Q8, razonamiento y residencia indefinida.
- Desactivadas la caché de prompts en RAM y las copias de contexto del servidor
  Dual, conservando el KV activo en GPU.
- Presupuesto máximo conservador de 16 GiB en la GPU de IA y 5,5 GiB en la de
  juego: incluye el consumo ajeno de Windows. Vigilancia durante carga y uso,
  cancelación ante exceso, falta de telemetría, juego activo u offload a CPU.
- Recuperación de procesos propios tras cierre inesperado, liberación manual
  y pruebas de regresión para selección, límites, autenticación y uso de ambas GPU.
- Prueba real reproducible `scripts/smoke_dual_gpu.py` para código, llamada de
  herramienta e imagen, sin escribir chats ni ejecutar las herramientas propuestas.

### Corregido

- La superposición de Epic Online Services ya no se confunde con un juego activo.
- Etiquetas del modelo Dual en chat y telemetría, adjuntos con el presupuesto
  del modelo grande y plazos de espera móviles adecuados para razonamiento local.

## [0.12.1] - 2026-09-10

### Corregido

- Compatibilidad con Expo Go SDK 57 en iPhone: migración desde SDK 54 a Expo
  57.0.21, React Native 0.86.3, React 19.2.3 y módulos nativos compatibles.
- Actualizado el estilo de la máscara del escáner QR y los tipos de desarrollo
  para las APIs actuales de React Native y TypeScript 6.
- Arranque automático de Metro sin `--offline` ni `EXPO_OFFLINE` heredado, para
  permitir el registro de la sesión exigida por Expo Go 57. Se mantiene el host
  privado de Tailscale y la supervisión de reinicios.
- Retiradas opciones nativas obsoletas y documentados el inicio de sesión con
  la misma cuenta en PC/iPhone y la reapertura si el proyecto no sale en recientes.
- Conservados identificador de app, claves de emparejamiento e historial local;
  actualizada la evaluación de dependencias en la documentación de seguridad.

## [0.12.0] - 2026-08-30

### Añadido

- Lanzador permanente **🎮 Jugar en mi PC** en Expo Go, con preparación de
  Sunshine, estado de Tailscale, host privado copiable y guía integrada para
  Moonlight.
- Emparejamiento desde Arfoxia mediante el PIN de cuatro cifras de Moonlight y
  acceso a la app con un Atajo de iOS o su ficha oficial como alternativa.
- Acceso directo a Moonlight también desde la pantalla offline de Arfoxia; un
  equipo ya emparejado se abre con el primer toque en **Jugar en mi PC**.
- Sunshine estable como servicio automático de Windows, captura de la pantalla
  conectada a la RTX 5060 Ti de 8 GB y ViGEmBus para el mando virtual.

### Cambiado

- Separado el plano de control HTTPS de Expo del streaming: la app de Arfoxia
  continúa por Tailscale Serve y Moonlight conecta directamente al host MagicDNS
  o a la IP privada del PC.
- Documentado el primer emparejamiento en la red local y la imposibilidad de
  despertar el PC desde fuera sin un segundo nodo siempre encendido en casa.
- Separados los estados de Sunshine local y conexión remota por Tailscale para
  no anunciar «Listo» cuando la red privada está desconectada; la app refresca
  el estado al volver desde Moonlight y usa áreas táctiles compactas de 44 pt.
- Actualizados los parches compatibles de Expo SDK 54 y sus dependencias no
  disruptivas; `expo-doctor` vuelve a superar todas sus comprobaciones.

### Seguridad

- Las credenciales aleatorias de Sunshine se guardan solo en el almacén local
  con la contraseña cifrada mediante DPAPI y ACL restringida; el guardado falla
  de forma cerrada si Windows no puede protegerlo. Nunca se envían a Expo,
  Ollama, registros ni Git.
- El puente solo puede iniciar el servicio exacto y llamar a la operación de PIN
  en el loopback literal; no expone una consola ni la API administrativa general
  de Sunshine y limita los intentos de emparejamiento a cinco por minuto.
- Cada cliente Moonlight nuevo necesita una autorización local, exacta y de un
  solo uso en el PC antes de que Arfoxia entregue el PIN a Sunshine.
- El panel web de Sunshine queda limitado al PC, sin Funnel ni UPnP, y el estado
  de emparejamiento solo refleja clientes realmente persistidos por Sunshine.
- Las reglas de firewall de Sunshine ya no aceptan cualquier puerto y origen:
  solo permiten sus puertos de streaming desde la LAN o la red privada de
  Tailscale; el panel administrativo no se publica.

## [0.11.4] - 2026-08-29

### Añadido

- Comprobación en vivo y con caché breve de los enlaces encontrados antes de
  entregarlos al modelo, al historial compartido o al navegador.
- Verificación específica de vídeos mediante oEmbed y el estado oficial de
  reproducción de YouTube, incluida la distinción entre un vídeo eliminado y
  uno válido que simplemente no permite incrustación.

### Cambiado

- Las peticiones explícitas como «pásame enlaces», «dame la fuente» o
  «recomiéndame vídeos» fuerzan una búsqueda actual y solicitan candidatos de
  reserva para sustituir resultados rotos.
- Los resultados de YouTube se deduplican por identificador real de vídeo y,
  si ninguno sigue disponible, Arfoxia abre la búsqueda canónica sin inventar
  un destino `watch`.

### Corregido

- Descartados enlaces con respuesta 404/410/451 y vídeos eliminados, privados,
  restringidos o no reproducibles antes de mostrarlos como fuentes válidas.
- Impedido que el modelo vuelva a insertar en Markdown o intente abrir una URL
  que no fue escrita por Gori ni verificada en la búsqueda del turno actual,
  incluso si disfraza el destino con escapes, entidades HTML o referencias.

### Seguridad

- Las comprobaciones web generales fijan una IP pública validada, conservan
  SNI y certificado TLS, revalidan cada redirección HTTPS y bloquean destinos
  locales, privados, credenciales, puertos alternativos y DNS mixto.
- Los sondeos usan límites estrictos de tiempo, concurrencia, redirecciones y
  cabeceras; no descargan cuerpos genéricos ni ejecutan contenido remoto.

## [0.11.3] - 2026-08-04

### Añadido

- Reloj local inmutable por turno en `Europe/Madrid`, con fecha, hora, ayer,
  mañana y límites de la semana disponibles para el modelo.
- Búsqueda específica de noticias con ventana diaria o semanal, fecha de
  referencia y metadatos verificables de publicación y fuente.

### Cambiado

- Documentado el repositorio canónico y el flujo obligatorio para acompañar
  cada cambio con changelog, pruebas, commit y subida a GitHub.
- Las expresiones «hoy», «ayer», «mañana» y «esta semana» se transforman en
  fechas ISO dentro de la consulta, por lo que la caché cambia cada día.
- Los recuerdos de otros chats muestran su fecha para evitar que un «hoy»
  antiguo compita con el reloj actual.

### Corregido

- Impedido que el modelo sustituya una consulta temporal determinista por una
  consulta antigua o sin fecha.
- Las noticias sin fecha verificable o fuera del periodo solicitado ya no se
  presentan como noticias actuales.
- Las fechas históricas escritas por Gori se respetan y no se sustituyen por
  «hoy»; las búsquedas de texto como el tiempo tampoco se filtran como noticias.
- Las consultas de noticias usan una frase breve y una fecha ISO natural; si
  el proveedor etiqueta mal el día, también se valida la fecha explícita de la
  URL antes de descartar una noticia vigente.

## [0.11.2] - 2026-07-29

### Añadido

- Mascota local animada para Windows con estado persistente, interacciones,
  cama, comida, juego y convivencia visual con Eevee de Codex.
- Conversaciones múltiples y memoria compartida entre el escritorio y Expo Go,
  con adjuntos, Markdown e historial local de hasta 150 GiB.
- Gestor de las dos GPU y perfiles Normal, Potencia y GPU de juego, con Ollama
  aislado por UUID y controles equivalentes desde el móvil.
- Búsqueda web normal e intensiva con fuentes, límites de resultados y
  tratamiento del contenido remoto como no confiable.
- Herramientas tipadas para aplicaciones, archivos, estado del PC y puente
  local con tareas de Codex.

### Cambiado

- Las órdenes de YouTube se resuelven mediante un enrutador determinista: los
  títulos y temas abren búsquedas canónicas y las órdenes contextuales pueden
  reutilizar el último tema escrito por Gori.
- Arfoxia mantiene separados los resultados de búsqueda de las sugerencias del
  modelo y comunica que Windows aceptó la apertura sin afirmar que la página
  terminó de cargar.

### Corregido

- Impedido que enviar un mensaje cree una conversación nueva de forma
  automática en escritorio o móvil.
- Corregidos el reinicio supervisado de Ollama y Expo Go, la visualización de
  tablas Markdown en móvil y la posición persistente de la cama y el limón.
- Bloqueados los identificadores de vídeo de YouTube inventados o no
  verificados.
- Respetadas órdenes negativas como «no abras», «nunca abras» y «búscalos, pero
  no los abras».

### Seguridad

- Los vídeos solo pueden abrirse si la URL fue escrita por Gori o devuelta por
  una búsqueda de ese mismo turno.
- Validación estricta de destinos HTTPS y rutas de YouTube antes de entregarlos
  al navegador predeterminado.
- Exclusión preventiva de tokens, autorizaciones, bases de datos, registros y
  archivos de entorno en las publicaciones del repositorio.
- Reglas explícitas para normalizar archivos de texto y conservar los recursos
  multimedia como binarios en Git.

[0.11.2]: https://github.com/IagoRV01/Arfoxia-Local-Ai-proyect-Spanish-/releases/tag/v0.11.2
[0.11.3]: https://github.com/IagoRV01/Arfoxia-Local-Ai-proyect-Spanish-/releases/tag/v0.11.3
[0.11.4]: https://github.com/IagoRV01/Arfoxia-Local-Ai-proyect-Spanish-/releases/tag/v0.11.4
[0.12.0]: https://github.com/IagoRV01/Arfoxia-Local-Ai-proyect-Spanish-/releases/tag/v0.12.0
