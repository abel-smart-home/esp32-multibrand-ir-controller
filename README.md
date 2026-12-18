# ESP32 Multibrand IR Controller + Home Assistant

**Repositorio oficial:** https://github.com/abel-smart-home/esp32-multibrand-ir-controller

ESP32 con emisor GPIO4, receptor GPIO14 invertido y alimentación IR GPIO21, integrado mediante ESPHome a Home Assistant. Se configura un perfil infrarrojo persistente desde un `select`, sin recompilar al cambiar entre motores instalados.

## Estado del proyecto

| Versión | Descripción | Estado |
| --- | --- | --- |
| `v0.1.0-alpha.1` | Hardware, RX/TX, Wi-Fi, OTA y diagnósticos | Pre-release histórico |
| `v0.2.0-alpha.1` | Mirage Magnum 22 controlado mediante `midea_ir` | Pre-release histórico; ON/temperatura/OFF probados |
| `v0.3.0-alpha.1` | Selector persistente multimarca | Pre-release publicado; persistencia probada |
| `v0.3.0-alpha.2` | 14 perfiles: AUX, Carrier, Hisense, Samsung y marcas sin protocolo | Pre-release publicado, CI aprobada |
| `v0.4.0-alpha.1` | Sincronización opcional del mando Midea; ventilador/modos/aletado | **Candidato**, pendiente de compilar en GitHub y probar hardware |

## Instalar V0.4 (solo después de pasar CI)

1. Guarda una copia de la configuración anterior del ESP32 y conserva `firmware/ir_multimarca_v03.yaml` como alternativa OTA.
2. En ESPHome Device Builder abre **el mismo dispositivo** `control-ir-multimarca-lab`.
3. Copia `firmware/ir_multimarca_v04.yaml`; conserva tus `!secret` privados.
4. Ejecuta **Validate** y luego **Install → Wirelessly**; verifica reconexión.
5. Perfil **Midea**: prueba COOL/OFF 24 °C, después DRY, FAN_ONLY, velocidades y oscilación. No supongas que estas funciones están verificadas hasta probarlas en el Mirage.
6. En el panel, activa **Sincronizar mando Midea**; espera 10 s tras el arranque y pulsa el control físico apuntando al receptor del ESP32. Verifica cambios del `climate` visible sin reenvío IR.
7. Ejecuta las pruebas documentadas en [`docs/PRUEBAS_V04.md`](docs/PRUEBAS_V04.md). Si falla sincronización, apaga el switch correspondiente; para regresar al firmware previo usa V0.3 por OTA.

## Arquitectura

- Una entidad `climate.template` visible: **Aire acondicionado IR Multimarca**, estado solicitado/inferido.
- Un selector persistente: **Perfil IR multimarca**. El catálogo y su orden se conservan íntegramente de V0.3.0-alpha.2.
- Motores internos: Midea, Coolix, Gree, LG, Daikin, Mitsubishi, HeatpumpIR AUX / Carrier MCA / Hisense AUD / Samsung AQV. Los perfiles Mabe, Duventus, General Electric y York **no transmiten IR** por carecer de protocolo confirmado.
- Apaga el equipo anterior antes de cambiar de perfil. La selección no transmite. Arranca en OFF sin comandos IR automáticos. Los otros motores continúan experimentales.
- Midea: COOL/OFF; V0.4 añade DRY, FAN_ONLY, ventilador y oscilación vertical como funcionalidades experimentales hasta pruebas físicas. HEAT deshabilitado.
- RX opcional: `midea_ir` escucha el control remoto; al recibir un estado compatible el panel se actualiza por `publish_state()` sin retransmitir IR. Apagado por defecto.

Documentación de V0.4: [`docs/ARQUITECTURA_V04.md`](docs/ARQUITECTURA_V04.md), [`docs/PRUEBAS_V04.md`](docs/PRUEBAS_V04.md), [`docs/RELEASE_NOTES_v0.4.0-alpha.1.md`](docs/RELEASE_NOTES_v0.4.0-alpha.1.md).

## Documentación de versiones anteriores

- [Instalación inicial y recuperación](docs/INSTALACION.md)
- [Configuración de hardware](docs/HARDWARE.md) y [Mirage Magnum 22](docs/MIRAGE_MAGNUM22.md)
- [Instalación V0.3 alpha.2](docs/INSTALACION_V03_ALPHA2.md), [marcas y protocolos](docs/MARCAS_Y_PROTOCOLOS.md), [arquitectura V0.3](docs/ARQUITECTURA_V03.md) y [pruebas V0.3](docs/PRUEBAS_V03.md)
- [Pruebas V0.2](docs/PRUEBAS_V02.md) y [historial de cambios](CHANGELOG.md)

## Seguridad y privacidad

Los secretos están en `secrets.yaml` local (ignorado por Git); **no incluir `.bin` con claves privadas en GitHub**. API y OTA nativa cifradas, portal web solo dentro de red local de confianza. Un comando IR emitido no confirma por sí mismo que el equipo físico haya obedecido.

Licencia del código original: MIT (véase `LICENSE`). Los componentes y bibliotecas de ESPHome conservan sus propias licencias.
