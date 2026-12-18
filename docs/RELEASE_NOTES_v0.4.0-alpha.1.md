# v0.4.0-alpha.1 — Sincronización Midea y controles avanzados

**Tipo:** pre-release experimental. **Estado inicial:** código preparado, pendiente CI y pruebas físicas.

## Cambios
- Nuevo `firmware/ir_multimarca_v04.yaml` basado en `v0.3.0-alpha.2`.
- Se mantiene la lista de 14 perfiles, sin reordenamientos que modifiquen la selección persistente.
- Recepción Midea/Coolix en motor `midea_ir` y sincronización opcional al `climate` público **sin reenviar IR**.
- Interruptor «Sincronizar mando Midea», inicialmente apagado por seguridad.
- Midea: modos COOL, DRY, FAN_ONLY, OFF; ventilador AUTO/LOW/MEDIUM/HIGH; aletas verticales OFF/VERTICAL.
- Los otros perfiles siguen limitados a COOL/OFF; sin protocolos inventados para Mabe, Duventus, GE o York.
- HEAT sigue deshabilitado, pendiente de modelo y pruebas.
- Protección de arranque: no reenvío IR y no usar estado de backend restaurado para encender el panel.
- Validaciones estáticas V0.4 y compilación CI añadida, conservando V0.1–V0.3.

## Evidencia
- **Confirmado antes de esta alfa:** Midea genérico en Mirage Magnum 22 (ON, temperatura, OFF); selector persiste tras reinicio; V0.3.0-alpha.2 validó GitHub Actions.
- **Pendiente de comprobar con esta alfa:** recepción del mando real; velocidades; DRY, FAN_ONLY, oscilación; reconexión/OTA; ausencia de reenvíos IR.

## Antes de publicar
1. GitHub Actions debe aprobar `esphome config` y `esphome compile` para V0.4.
2. OTA a ESP32 de prueba, no a equipos clientes.
3. Documentar pruebas en `docs/PRUEBAS_V04.md` y actualizar estas notas con resultados reales.
4. Publicar `v0.4.0-alpha.1` como pre-release solo después de corregir los fallos críticos.

**Nunca adjuntar binarios con credenciales privadas** a un repositorio público.
