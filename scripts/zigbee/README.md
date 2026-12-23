# Control de una lámpara Zigbee desde TouchDesigner

Este módulo conecta un coordinador Zigbee Sonoff (EFR32) a una lámpara y permite
controlarla desde TouchDesigner mediante OSC. El código de control Zigbee se
ejecuta como un proceso independiente de TouchDesigner.

## Configuración de la red

La configuración Zigbee compartida está definida en
[config_comun.py](./config_comun.py), importada por [config.py](./config.py) y
[lampara.py](./lampara.py):

- `PUERTO`: puerto serie del coordinador. Se puede sobrescribir en la terminal
  con `ZIGBEE_PUERTO`; el valor inicial es `/dev/cu.usbserial-211130`. Tras
  verificar el dongle, `discover` guarda el puerto en
  `herramientas/scripts/zigbee/.env`.
- `CANAL`: canal Zigbee `15`.
- `BASE_DATOS`: `zigbee.db`, donde Zigpy guarda la red y los dispositivos
  emparejados. Ejecuta los comandos desde la raíz del repositorio para que
  ambos procesos usen la misma base de datos.
- `CLUSTER_ONOFF`: `0x0006`, el cluster Zigbee utilizado para controlar la lámpara.

El entorno del repositorio incluye las dependencias necesarias. Desde la raíz:

```bash
source venvTD311/bin/activate
```

### Emparejar y comprobar dispositivos

Ejecuta estos comandos desde la raíz del repositorio y con el entorno virtual
activo. La acción `discover` enumera los puertos USB serie y comprueba que el
seleccionado responda al protocolo Bellows/EZSP:

```bash
source venvTD311/bin/activate
python herramientas/scripts/zigbee/config.py discover
```

Si hay varios puertos, el comando permite elegir uno interactivamente. También
se puede seleccionar directamente:

```bash
python herramientas/scripts/zigbee/config.py discover --puerto /dev/cu.usbserial-3130
```

La prueba usa una base de datos temporal: verifica el dongle sin formar ni
modificar la red Zigbee. Si responde, guarda `ZIGBEE_PUERTO` en
`herramientas/scripts/zigbee/.env`. Tanto `config.py` como `lampara.py` leen ese
mismo valor mediante `config_comun.py`; no hace falta copiarlo entre scripts ni
exportarlo manualmente. El `.env` es local y está excluido de Git.

Si `discover` informa de que no pudo guardar el archivo, o se quiere configurar
el puerto manualmente, se puede copiar la plantilla y editar el valor:

```bash
cp herramientas/scripts/zigbee/.env.example herramientas/scripts/zigbee/.env
# Edita ZIGBEE_PUERTO en herramientas/scripts/zigbee/.env
```

Una variable `ZIGBEE_PUERTO` exportada en la terminal tiene prioridad sobre el
valor del `.env`. Si `discover` avisa que esa variable contiene otro puerto,
ejecuta `unset ZIGBEE_PUERTO` para usar el puerto guardado.

El flujo de descubrimiento y arranque es:

```mermaid
flowchart TD
    A[Activar venv desde la raíz] --> B[Ejecutar config.py discover]
    B --> C[Enumerar puertos USB serie]
    C --> D{¿Se detectó algún puerto?}
    D -- No --> I[Conectar el dongle y revisar permisos]
    D -- Sí --> E{¿Hay varios puertos?}
    E -- Sí --> F[Elegir puerto o usar --puerto]
    E -- No --> G[Usar el único puerto]
    F --> H[Comprobar respuesta Bellows/EZSP]
    G --> H
    H --> J{¿Responde como dongle Zigbee?}
    J -- No --> R[Revisar puerto, conexión y proceso que lo usa]
    J -- Sí --> K[Guardar ZIGBEE_PUERTO en .env]
    K --> L[config.py y lampara.py leen config_comun.py]
    L --> M{¿La red Zigbee ya está formada?}
    M -- No --> N[Emparejar con config.py pair]
    M -- Sí --> O[Iniciar el control con lampara.py]
    N --> O
```

Si la red aún no está formada, abre el emparejamiento durante 120 segundos:

```bash
python herramientas/scripts/zigbee/config.py pair
```

Mientras la ventana está abierta, pon la lámpara en modo de emparejamiento
(normalmente, manteniendo pulsado su botón de reset durante 5–10 segundos).
Para cambiar la duración, por ejemplo a 60 segundos:

```bash
python herramientas/scripts/zigbee/config.py pair --segundos 60
```

Lista los dispositivos guardados:

```bash
python herramientas/scripts/zigbee/config.py devices
```

También se pueden enviar comandos de prueba desde la terminal, indicando el
dispositivo por dirección IEEE, dirección NWK, fabricante o modelo:

```bash
python herramientas/scripts/zigbee/config.py on --dispositivo 0xFF47
python herramientas/scripts/zigbee/config.py off --dispositivo 0xFF47
python herramientas/scripts/zigbee/config.py toggle --dispositivo 0xFF47
```

## Uso de `lampara.py` con TouchDesigner

`lampara.py` busca la lámpara por la dirección NWK `0xFF47`. Primero debe estar
emparejada y guardada en la misma base de datos. El script no crea una red
nueva; si no encuentra la red, el dispositivo o el cluster OnOff, muestra un
error y termina.

1. Activa el entorno virtual y, desde la raíz del repositorio, inicia el script
   en una terminal interactiva:

   ```bash
   source venvTD311/bin/activate
   python herramientas/scripts/zigbee/lampara.py
   ```

2. Configura los nodos OSC de TouchDesigner:
   - Un **OSC Out DAT** envía a `127.0.0.1:10001`, donde escucha `lampara.py`.
   - Un **OSC In DAT** escucha en el puerto `10000`, donde recibe los mensajes
     enviados por `lampara.py`.

   Por tanto, TouchDesigner y el script se comunican en ambos sentidos, pero
   usando puertos y mensajes distintos:

   | Sentido | Dirección OSC y argumento | Resultado |
   | --- | --- | --- |
   | TouchDesigner → `lampara.py` (UDP `10001`) | `/lampara/on` con número `1` | Encender |
   | TouchDesigner → `lampara.py` (UDP `10001`) | `/lampara/toggle` con número `1` | Alternar estado |
   | TouchDesigner → `lampara.py` (UDP `10001`) | `/lampara/off` con número `1` | Apagar |
   | `lampara.py` → TouchDesigner (UDP `10000`) | `/lampara/estado` con número `1` | Estado real: encendida |
   | `lampara.py` → TouchDesigner (UDP `10000`) | `/lampara/estado` con número `0` | Estado real: apagada |

   En las rutas de entrada, `0` se ignora y `1` activa la acción. El único mensaje
   de salida es `/lampara/estado`, con el estado real leído del atributo `on_off`
   tras cada comando (tanto OSC como tecla local); TouchDesigner lo usa para
   actualizar `/project1/estado_dispositivos` y no debe reenviarlo como comando.

3. El flujo completo es:

   ```mermaid
   sequenceDiagram
       participant TD as TouchDesigner
       participant Script as lampara.py
       participant Lampara as Lampara Zigbee
       participant Terminal

       TD->>Script: OSC UDP 10001: /lampara/on, /lampara/toggle, /lampara/off (1)
       Script->>Lampara: Comando Zigbee OnOff
       Terminal->>Script: Tecla 1, 2 o 0
       Script->>Lampara: Comando Zigbee OnOff
       Lampara-->>Script: Lectura del atributo on_off
       Script-->>TD: OSC UDP 10000: /lampara/estado 0 o 1
   ```

   Después de cada comando aceptado (OSC o tecla local), `lampara.py` consulta el
   estado real del atributo OnOff y envía `/lampara/estado` con `1` si está
   encendida o `0` si está apagada. `lampara.py` también acepta `q` para salir;
   mantén el proceso abierto mientras uses OSC.

Para comprobar qué mensajes llegan a TouchDesigner sin abrir el proyecto, se
puede ejecutar en otra terminal:

```bash
python herramientas/scripts/zigbee/osc_test.py
```

Este servidor de prueba escucha en `127.0.0.1:10001`; úsalo en lugar del OSC Out
DAT de TouchDesigner, no al mismo tiempo, porque ambos necesitan ese puerto.

## Control por postura (MediaPipe + OSC)

`proyectos/osc_lampara.toe` también permite alternar la lámpara levantando la
mano derecha estirada. La detección corre fuera de TouchDesigner, ya que TD no
tiene MediaPipe instalado:

```bash
source venvTD311/bin/activate
python scripts/pipe/pipe_pose.py
```

El script envía `/pose/mano_derecha_estirada` con `1.0` o `0.0` al puerto `10000`,
donde escucha el OSC In CHOP `oscinTD`. Dentro de `componentes/principal.toe`:

- `enrutador` (Script CHOP), con `enrutador_callbacks`, detecta flancos de
  subida de la pose y del botón `T1` del mando HTML y emite un único pulso de un
  frame en `lampara/toggle` (`CookLevel.ALWAYS` para que vuelva a `0`). El botón
  ON/OFF del mando (`M2`) genera `lampara/on` o `lampara/off` según el estado
  guardado; el teclado `a`/`s`/`d` genera las mismas tres salidas.
- `rename1` está en paso-through (`*` → vacío) y `oscoutZigbee` envía los canales
  `lampara/on`, `lampara/toggle` y `lampara/off` al puerto `10001`, donde
  `lampara.py` actúa con `1` e ignora `0`.
- El `tableDAT` `/project1/estado_dispositivos` guarda el estado de la lámpara:
  se actualiza con `/lampara/estado` (valor real) y de forma optimista al enviar
  un comando. `execute1` lo reenvía al mando como `td_lampara` para sincronizar
  el botón ON/OFF sin crear bucles de realimentación.

Cada gesto produce un solo toggle. Para probar sin cámara se puede inyectar el
mensaje directamente:

```bash
python -c "from pythonosc import udp_client; udp_client.SimpleUDPClient('127.0.0.1',10000).send_message('/pose/mano_derecha_estirada',[1.0])"
```