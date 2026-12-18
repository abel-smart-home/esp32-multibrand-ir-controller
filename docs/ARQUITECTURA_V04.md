# Arquitectura V0.4 — mando original y funciones avanzadas

## Base heredada de V0.3

Se mantiene el catálogo de **14 perfiles** con el mismo `select` (misma secuencia y mismo ID `ir_profile`) y un único `climate.template` público. Los motores (`midea_ir`, `coolix`, `gree`, `climate_ir_lg`, `daikin`, `mitsubishi`, HeatpumpIR `aux`, `carrier_mca`, `hisense_aud`, `samsung_aqv`) siguen internos. Mabe, Duventus, General Electric y York permanecen sin protocolo, sin emitir IR.

## Flujo de órdenes HA hacia IR

Home Assistant → climate `ir_frontend` → `on_control` valida perfil/capacidades → `backend->make_call().perform()` → GPIO4. Los estados se publican como **solicitados**, no confirmados.

- Midea: COOL/OFF, DRY, FAN_ONLY, ventilador AUTO/LOW/MEDIUM/HIGH y aletas OFF/VERTICAL, según el backend nativo de ESPHome. Pruebas físicas de las nuevas funciones pendientes.
- Otros perfiles: solo COOL/OFF hasta probar sus capacidades; llamadas avanzadas rechazadas sin transmisión.
- HEAT deshabilitado a propósito.

## Flujo RX desde control remoto original (solo Midea)

Control original → GPIO14 → `midea_ir` interno con `receiver_id: ir_rx` → `on_state` → filtro de perfil Midea, switch opt-in y periodo de arranque → copia de modo/temperatura/ventilador/aletas a `ir_frontend` → `publish_state()`; **no se ejecuta ninguna orden `climate.control` ni `remote_transmitter`**.

El switch «Sincronizar mando Midea» arranca apagado y se puede activar en HA. No hay sincronización automática de otras marcas.

## Persistencia

- `select.template` de V0.3 conserva exactamente orden e ID, para preservar perfiles existentes.
- `climate.template` utiliza `NO_RESTORE`, en el arranque queda en OFF.
- No se reenvían comandos desde `setup`, `on_boot`, `on_state` ni al seleccionar.
- Se descartan estados Midea recibidos durante los primeros 10 segundos de arranque, evitando que la restauración del backend anuncie un ON antiguo.

## Próximos pasos

Validar físicamente todas las funciones Midea del modelo de prueba; luego extender RX selectivo a protocolos que lo implementen, separar capacidades por perfil, y explorar el motor propio/IRremoteESP8266 para York y modelos faltantes.
