# Auditoría de rendimiento local — 2026-11-03

## Equipo y restricciones

- Windows, Ollama **0.40.14**, Ryzen 7 5800X3D, 32 GB de RAM.
- RTX 5060 Ti de 16 GB: PCIe 4.0 ×8, pantalla activa y memoria compartida con
  el escritorio. RTX 5060 Ti de 8 GB: PCIe 3.0 ×4, sin pantalla activa.
- Dual conserva el modelo `qwen3.8:27b-q4_K_M`, **32.768 tokens**, caché KV Q8,
  Flash Attention, una petición simultánea y razonamiento nativo `high`
  (extra high de este modelo). No se cambia la cuantización.
- Límites originales: hasta la capacidad de la tarjeta de 16 GB y hasta
  **5.632 MiB en la de 8 GB**, contando también otras aplicaciones. El muestreo
  de producción sigue siendo cada 20 segundos; sus avisos no descargan el modelo.
- No se descargaron modelos nuevos ni se escribieron conversaciones. La IA
  estaba pausada antes de las pruebas y se deja pausada después.

## Hallazgos y configuración elegida

El reparto anterior `86,14` dejaba sin margen suficiente a la tarjeta que
también dibuja Windows. La prueba se detuvo al bajar de 128 MiB libres; no se
aceptó una medición obtenida paginando memoria o superando los límites.
El reparto `80,20` con MTP de cuatro tokens tampoco dejó margen suficiente.

Se selecciona **`75,25`, batch 128 y MTP de un token**. Son proporciones de
capas/pesos, no un porcentaje exacto del uso final de VRAM: hay que sumar KV,
estados recurrentes, proyector visual, buffers de cálculo y escritorio.

Ollama 0.40.14 detecta automáticamente las cabezas MTP de estos modelos y usa
cuatro borradores por defecto. Se fija explícitamente `draft_num_predict=1`
para no depender de un valor cambiante del servidor. Cuatro borradores dieron
resultados más rápidos (hasta 43 tok/s), pero una pasada High volvió a quedar
sin margen suficiente en la tarjeta principal. **No se seleccionó ese pico
como configuración de producción.**

Los servidores propios de una sola GPU ya no heredan variables `LLAMA_ARG_*`,
`GGML_*` u opciones Ollama de otros perfiles. Se conserva la ruta de modelos
compartida; se fijan UUID, caché Q8, Flash Attention y una petición simultánea.
Todos los turnos solicitan las capas en GPU (`num_gpu=999`), sin fallback
silencioso a capas en CPU. Esto no significa cero RAM del proceso: tokenización,
carga, entradas y buffers auxiliares siguen necesitando memoria del sistema.

## Mediciones

Servidor temporal propio en `127.0.0.1:11437`, sin tocar los servidores del
usuario. Se excluye la primera pasada de cada serie de las cifras «en caliente».
Se conserva el contexto configurado de cada perfil. Fórmula de generación:
`eval_count / (eval_duration / 1e9)`.

| Prueba | Configuración | Generación en caliente |
|---|---|---:|
| 4B en tarjeta de IA | 4K, batch 512, MTP 4, sin pensamiento | 57,6 tok/s |
| 4B en tarjeta de juego | 4K, batch 512, MTP 4, sin pensamiento | 59,5 tok/s |
| 9B adaptativo | 32K, batch 512, MTP 4, sin pensamiento | 44,1 tok/s |
| Dual sin MTP | 32K, 75/25, batch 128, sin pensamiento | 20,1–20,8 tok/s |
| **Dual elegido** | **32K, 75/25, batch 128, MTP 1, sin pensamiento** | **33,1–33,2 tok/s** |
| **Dual elegido con High** | **Mismas condiciones, temperatura 1, High** | **30,3–30,8 tok/s** |
| **Dual elegido con High y entrada larga** | **18.758 tokens de entrada, temperatura 1** | **28,7 tok/s** |
| Dual elegido con imagen | MTP 1, imagen local de la mascota | 31,3 tok/s |
| Dual no seleccionado | MTP 4, temperatura 1, High | 43,0 tok/s; otra pasada sin margen |

Las series cortas usan 128 tokens de salida con temperatura 0 y semilla 42;
High usa 256 tokens con temperatura 1. La imagen no contiene datos personales.
Cada número corresponde a su propia carga: no se comparan como si fueran el
mismo prompt. El conteo de High incluye los tokens internos de razonamiento,
no solo las palabras visibles. No representa tiempo de búsqueda web/herramientas.

La entrada de 18.758 tokens tardó 25,7 segundos en procesarse. La pasada en
caliente duró 34,9 segundos en total, pese a generar a 28,7 tok/s. La primera
pasada añadió unos 19,5 segundos de carga del modelo (54,1 segundos en total).
Los máximos muestreados de la configuración elegida fueron 15.831 MiB en la
tarjeta de 16 GB y 5.407 MiB en la de 8 GB, incluyendo el resto del escritorio.
El muestreo no equivale a un límite físico continuo de asignación de memoria.

Con MTP 4 se comprobó además una entrada sintética de 8.620 tokens: 35,0–37,3
tok/s de generación y unos 11 segundos para procesar la entrada. No se usa esa
serie para atribuir una mejora a la configuración finalmente elegida.

Los registros anteriores contenían respuestas de 11–14 tok/s con cerca de
18.500 tokens de entrada. No constituyen un A/B equivalente: difieren el prompt,
la longitud y el estado de memoria. Tampoco es correcto prometer 20–35 tok/s
para cualquier consulta basándose en una estimación de otro chat.

### Potencia: límite pendiente de hardware/memoria disponible

`qwen3.6:27b-q4_K_M` con 8K en la tarjeta principal, tal como está configurado
ese perfil, agotó el margen libre. También se probó batch 128 sin MTP: no bastó.
No se aceptó offload a CPU ni se cambió a otro modelo para fabricar una cifra.
Su error de falta de memoria ahora recomienda liberar VRAM o seleccionar Dual,
sin hacer esos cambios automáticamente.

Windows sigue usando la tarjeta de 16 GB. Mover físicamente las conexiones de
pantalla a otra tarjeta podría liberar memoria allí, pero **obligaría a volver
a medir el reparto Dual**: el escritorio pasaría a consumir parte del límite
de 5,5 GiB de la otra tarjeta. No se cambiaron conexiones, controladores, BIOS,
frecuencias, voltajes ni configuraciones de seguridad.

## Repetir las pruebas

Usar el Python del proyecto desde su raíz. Pausar la IA y cerrar manualmente
sus modelos residentes primero. El script se niega a ejecutarse con un juego,
trabajo activo, otro modelo residente o puerto ocupado. Solo detiene el proceso
de benchmark cuya identidad y entorno ha comprobado.

```powershell
.venv\Scripts\python.exe scripts/benchmark_local_models.py --profile dual --variant high --think high --temperature 1 --tokens 256
.venv\Scripts\python.exe scripts/benchmark_local_models.py --profile dual --variant vision --vision
.venv\Scripts\python.exe scripts/benchmark_local_models.py --profile dual --variant long --long --prompt-paragraphs 480 --think high --temperature 1 --tokens 256 --samples 1
.venv\Scripts\python.exe scripts/benchmark_local_models.py --profile normal --variant normal --batch 512 --draft 4
```

Los resultados JSON y logs se guardan en `work/`, ignorado por Git; no deben
publicarse sin revisar rutas y otros datos locales. Las pruebas no llaman
herramientas del modelo ni ejecutan su texto.

## Fuentes técnicas

- [Ollama: opciones y valor predeterminado de borradores, versión 0.40.14](https://github.com/ollama/ollama/blob/v0.40.14/api/types.go).
- [Ollama: detección MTP y argumentos del runner](https://github.com/ollama/ollama/blob/v0.40.14/llm/llama_server.go).
- [Ollama: GPU, contexto, Flash Attention y caché](https://docs.ollama.com/faq).

Estas fuentes describen el funcionamiento; las velocidades de arriba son
mediciones locales, no cifras tomadas de las fuentes ni garantías comerciales.
# Perfiles Dual opcionales (texto y visión nativa)

No sustituyen el Dual original. El perfil Qwen 4 requiere la edición GGUF
[compacta de aretaic](https://huggingface.co/aretaic/Qwen4-35B-A3B-19GiB-GGUF):
el [paquete de Ollama](https://ollama.com/library/qwen4/tags) ocupa unos 36–37 GB,
por encima de los 24 GB de VRAM conjuntos. Obliterated usa el
[Qwen 3.8 27B Q4_K_M de mradermacher](https://huggingface.co/mradermacher/Qwen3.8-27B-OBLITERATED-GGUF).
Son conversiones de terceros. Ambos perfiles comparten las herramientas y
los permisos del Dual estándar, incluido el modo de programación. Con
`--vision`, Ollama asocia los mismos pesos con el proyector nativo
[F16 de Qwen 4](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/3260a77d6f04ad2a5b227b1915b6a1d148140fad/mmproj-F16.gguf)
o [Q8 de Obliterated](https://huggingface.co/mradermacher/Qwen3.8-27B-OBLITERATED-GGUF/blob/dbbce297ddae630724fe47ca14107659497f03de/Qwen3.8-27B-OBLITERATED.mmproj-Q8_0.gguf).
El modelo elegido recibe los píxeles del adjunto directamente en el chat,
sin otro modelo ni un servicio externo. El instalador conserva la etiqueta
de texto y registra otra terminada en `-vision`. Sin proyector, el chat
explica la limitación en vez de interpretar una imagen que no ha recibido.

| Perfil | GGUF | Reparto inicial 16/8 GB | Contexto de Arfoxia | Batch |
|---|---:|---:|---:|---:|
| Qwen 3.8 27B Obliterated | 15,66 GiB | 65/35 | 16.384 | 128 |
| Qwen 4 35B-A3B compacto | 18,99 GiB | 59/41 | 16.384 | 64 |

Desde el 17 de diciembre, Qwen 4 y los dos perfiles Qwen 3.5 4B usan
16.384 tokens de contexto por defecto. Incluyen instrucciones, herramientas,
historial y salida; no equivalen a 16.384 tokens de respuesta. Las mediciones
de noviembre del 4B corresponden a la ventana anterior de 4.096 tokens.
La comprobación previa de Dual estima también la caché KV Q8 de atención
completa (170 MiB en Qwen 4 y 544 MiB en Obliterated a 16.384 tokens).
En Qwen 4 se suman 42,5 MiB de caché del indexador.
Para visión se reservan además 1.120 MiB en Qwen 4 o 864 MiB en Obliterated
en la GPU de 16 GB (proyector y cálculo). Se limita la resolución dinámica
a 1.536 tokens por imagen dentro de la ventana compartida. En pruebas locales
ambos perfiles transcribieron el texto e identificaron correctamente dos
figuras, sus colores y posiciones en un PNG de 640 × 360.

El reparto es un objetivo por capas, no un porcentaje exacto de bytes.
En Obliterated, el reparto 65/35 cargó 66/66 capas en GPU y situó la salida
en la tarjeta de 8 GB. Los pesos ocuparon 9.402,66 y 5.685,66 MiB, con
340 y 204 MiB de caché KV respectivamente. Sumando 640 MiB por GPU para
estado recurrente, cálculo y margen, la comprobación previa requiere
10.383 y 6.530 MiB disponibles dentro de los límites. El modelo recuperó
una clave del inicio de una entrada de 16.122 tokens en la prueba local.

Con Ollama 0.40.22, Qwen 4 cargó 42/42 capas en GPU, con 10.142,71 MiB
de pesos en la de 16 GB y 5.866,45 MiB en la de 8 GB. Las tablas de entrada
(3.261,96 MiB en CUDA_Host) no se descuentan de la VRAM. Con los pesos
redondeados hacia arriba, ambas cachés y 512 MiB de margen por tarjeta,
Arfoxia requiere 10.783 y 6.464 MiB disponibles, respectivamente. El
límite de 7.168 MiB de la segunda tarjeta incluye el escritorio.

Prueba local con el modelo ya caliente: recuperó correctamente una clave
al inicio de 16.360 tokens de entrada (12,77 s de lectura y 0,22 s para
9 tokens de salida). Es una prueba de contexto, no de velocidad sostenida.

#### Qwen 4 y Qwen 3.8 Obliterated: salida y llamadas largas

La ventana de 16.384 tokens se comparte entre entrada, razonamiento y salida.
Ambos perfiles permiten 4.096 tokens de salida por turno. En una prueba local
con Qwen 4, Ollama devolvió HTTP 500 al truncar los argumentos JSON de `file_operation`
en 2.048 tokens. Con 4.096 disponibles, la misma llamada terminó en 3.223
tokens y contenía los 820 números esperados. No se ejecutó la operación.

En Obliterated, Arfoxia envía `think: true` para usar el nivel predeterminado
`xhigh` de la plantilla. Esta rechaza `high` con HTTP 500 antes de generar,
y la API nativa de Ollama 0.40.22 no acepta `xhigh` como valor explícito.

Ollama puede retener los argumentos hasta completar el JSON. En una prueba
local con Obliterated sin razonamiento, el plazo de 120 segundos interrumpió
la llamada en curso (HTTP 500). Con 300 segundos, la misma petición terminó
en 2 min 20 s (HTTP 200, 2.823 tokens, 20,27 tokens/s). Se comprobaron los
720 números en memoria, sin ejecutar la escritura. El plazo ampliado se
aplica a Obliterated con herramientas, también fuera del modo de código.

En ambos perfiles Arfoxia pide un solo paso por turno. Si Ollama notifica fin prematuro del
JSON de una herramienta o `done_reason: length`, descarta el turno antes de
despachar acciones y vuelve a pedir solo el paso pendiente una vez, sin
razonamiento y con hasta 6.144 tokens si caben en la ventana. Los resultados
anteriores se conservan. Si vuelve a cortarse, bloquea el encargo sin ejecutar
fragmentos. Otros errores HTTP no activan esta recuperación.

Ambos perfiles usan Flash Attention y caché KV Q8, sin borrador especulativo.
Al activar, Arfoxia
comprueba el espacio libre, la residencia de las capas en GPU y el uso de
las dos tarjetas; si falla, no conserva el modelo cargado. No se activan
durante un juego. Descarga los modelos desde Arfoxia antes de jugar.

Instala desde la raíz con Ollama actualizado y una carpeta dedicada en una
unidad con espacio para los GGUF, las copias importadas y el margen libre:

```powershell
.venv/Scripts/python.exe scripts/install_dual_models.py --directory D:/ArfoxiaDualModels --profile all --vision
```

Con los modelos de texto ya instalados, esta orden solo descarga los dos
proyectores (1,53 GB en total). La nueva etiqueta se emplea al volver a
activar el perfil; no sustituye un modelo en uso. Omite `--vision` para
una instalación inicial de texto. Puedes usar `--profile obliterated` o
`--profile qwen4`. Reejecutar reanuda
un archivo parcial válido. Se verifican tamaños y SHA‑256; el importador usa
un Ollama temporal en loopback sin cargar los pesos en las GPU. La UI
detecta los modelos registrados en la biblioteca local, sin copiar modelos
ni rutas privadas al repositorio.
