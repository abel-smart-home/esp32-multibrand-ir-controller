# Pruebas físicas — V0.4.0-alpha.1 (Mirage Magnum 22)

**Estado:** candidato; resultados físicos pendientes. No instalar hasta que GitHub Actions
apruebe la configuración y compilación. Las pruebas de código se ejecutan en GitHub,
no necesitas hacerlas tú.

## 1. Preparación e instalación (V04-02)

- Necesitas el ESP32 que ya funciona con V0.3, Home Assistant, ESPHome Device Builder
  y el control original del Mirage Magnum 22. No se requiere otro minisplit.
- Apaga el aire con el mando original. Evita ciclos rápidos de apagado/encendido;
  respeta el retardo de protección del equipo.
- Guarda una copia del YAML que funciona actualmente y conserva tus secretos locales.
- En ESPHome, abre **el mismo dispositivo**. Reemplaza su YAML por
  [ir_multimarca_v04.yaml](../firmware/ir_multimarca_v04.yaml); conserva cualquier
  personalización de nombre/red que tu instalación necesite. Validate → Install →
  Wirelessly. Si falla no continúes: comparte el log.
- En HA abre el dispositivo **Control IR Multimarca LAB**, y revisa que aparezcan:
  **Aire acondicionado IR Multimarca**, **Perfil IR multimarca**,
  **Sincronizar mando Midea** y **Reiniciar controlador IR**.
- Selecciona **Midea**, deja **Sincronizar mando Midea** apagado y espera
  al menos 10 segundos después de arrancar. El ESP32 debe estar en línea.

## 2. Control desde Home Assistant

En todos estos pasos usa la entidad **Aire acondicionado IR Multimarca**. Haz
cada cambio por separado, apunta el ESP32 al minisplit y observa el equipo real.
Si el equipo no tiene una función, anota No aplica; si no puedes distinguir el
resultado físico, anota No comprobado. No basta con que cambie el icono de HA.

| ID | Qué hacer | Qué debería pasar |
| --- | --- | --- |
| V04-03 | Selecciona Frío (COOL), 24 °C; cambia a 23 °C y luego 25 °C. | El Mirage enciende y sigue la consigna (ver display si la muestra). |
| V04-04 | En Frío, elige ventilador Bajo, Medio, Alto y Automático, uno por uno. | Cambia la velocidad/ajuste del ventilador. Anota cada opción que responde; Automático puede variar por sí solo. |
| V04-05 | Selecciona Seco/Deshumidificación (DRY). | El Mirage acepta ese modo si lo admite; el panel indica DRY. |
| V04-06 | Selecciona Solo ventilador (FAN_ONLY). | El Mirage cambia a ventilación si admite el modo. |
| V04-07a | Regresa a Frío; selecciona oscilación Vertical y luego desactívala. | Las aletas comienzan y dejan de oscilar; anota qué sucede. |
| V04-03b | Selecciona Apagado (OFF). | El aire se apaga y HA muestra OFF. |

## 3. Sincronización con el control original

Aquí la dirección cambia: ahora pulsas el **mando físico**, no el panel de HA.
Orienta el mando de modo que lo reciban tanto el ESP32 como el minisplit.
Para diagnóstico, abre Logs del dispositivo desde ESPHome Device Builder.
No es necesario que el usuario demuestre eléctricamente la ausencia de TX:
si no hay analizador/receptor IR independiente, registra sólo los efectos
observados y los logs. La comprobación de ausencia de TX quedará pendiente.

| ID | Qué hacer | Qué debería pasar |
| --- | --- | --- |
| V04-09 | Activa **Sincronizar mando Midea**. Con el mando original selecciona Frío a 24 °C, luego 23 °C y 25 °C. | HA refleja los ajustes recibidos; el log puede indicar `Estado Midea copiado al panel sin TX`. |
| V04-10 | Usa el mando original para apagar. Luego, respetando el tiempo de protección, enciende desde el mando. | HA cambia a OFF y vuelve a COOL, sin órdenes inesperadas o cambios repetidos observables. |
| V04-11 | Apaga **Sincronizar mando Midea**. Cambia la temperatura sólo con el mando original. | El equipo real cambia, pero el valor mostrado en HA no se modifica por el mando. Es intencional. |

Si ningún cambio del mando aparece en HA, acerca el mando al receptor
del ESP32 (20–50 cm) y comparte el log de esa prueba. El estado es inferido
por IR; no equivale a confirmación directa desde el minisplit.

## 4. Reinicio y perfiles (sin otros aires)

- Apaga físicamente el Mirage antes de cambiar de perfil.
- Durante las pruebas de perfiles alternativos aparta/tapa el emisor IR para que
  ninguna orden experimental llegue a equipos en uso.

| ID | Qué hacer | Qué debería pasar |
| --- | --- | --- |
| V04-08 | Con perfil Midea, reinicia el ESP32 desde HA. Espera a que vuelva en línea. | El panel queda OFF, el switch de sincronización apagado y no se observa un encendido inoportuno. |
| V04-12 | Selecciona AUX (experimental); espera 2 minutos para permitir el guardado y reinicia el ESP32. | Al reconectar debe seguir seleccionado AUX, sin cambiar a Midea. |
| V04-14 | Con AUX seleccionado, intenta elegir DRY o cambiar velocidad u oscilación en HA. | El panel no debe adoptar la orden avanzada; el log señala el rechazo sin TX. Si no aparece el control, anótalo. |
| V04-13 | Selecciona Mabe (sin protocolo confirmado) y pulsa **Probar perfil: frío 24 °C**. | HA sigue OFF y el log advierte que no hay protocolo confirmado. No se debe generar TX. |
| V04-15 | Regresa a Midea. Si puedes interrumpir temporalmente sólo el Wi-Fi del ESP32, verifica que vuelve a estar en línea al restaurarlo. | Recupera la conexión sin reinstalar; la primera OTA exitosa ya acredita esa operación. Si no puedes probar la desconexión, déjala pendiente. |

Al terminar, vuelve a seleccionar Midea y deja el aire y la sincronización
apagados. Si falla el firmware, conserva los logs y usa el YAML anterior
V0.3 por OTA si el controlador sigue accesible.

## 5. Resultado para compartir

Responde Correcto, Falló, No aplica o No comprobado en cada línea; añade
el comportamiento observado o captura/log cuando haya anomalías.

```text
V04-02  Instalación OTA y conexión:
V04-03  Frío, temperatura y apagado:
V04-04  Ventilador (bajo/medio/alto/auto):
V04-05  DRY:
V04-06  FAN_ONLY:
V04-07a Aletas:
V04-09  Mando físico cambia temperatura en HA:
V04-10  Mando físico enciende/apaga en HA:
V04-11  Sincronización apagada:
V04-08  Reinicio sin encender el equipo:
V04-12  Perfil guardado tras reinicio:
V04-14  AUX rechaza ajustes avanzados:
V04-13  Mabe no acepta orden:
V04-15  Reconexión Wi-Fi:
Observaciones:
```

**V04-07b (laboratorio, no manual):** comprobar una sola llamada que combine modo y oscilación y verificar el orden de las tramas con un receptor independiente. Pendiente de instrumental.

**V04-01:** Configuración y compilación V0.1–V0.4 desde GitHub Actions,
pendiente de ejecución; no forma parte de las pruebas manuales.
