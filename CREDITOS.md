# Créditos

Mapatche reúne parches de Morphe de distintos autores. Aquí se anota de dónde viene cada uno.

## Parches incluidos

| Parche | App | Autor original | Origen | Licencia | Cambios en Mapatche |
|---|---|---|---|---|---|
| Spotify branding | Revera (`app.revera.dev`, `app.revera`) | tomi38 | [revera-morphe-patches](https://github.com/tomi38/revera-morphe-patches) | GPLv3 | Jhonnyer457 (2026): paquete renombrado y reorganizado por app |

## Base del proyecto

- [morphe-patches-template](https://github.com/MorpheApp/morphe-patches-template) (Morphe): estructura de Gradle y generador de la lista de parches (`PatchListGenerator.kt`). Ver `NOTICE`.
- [myspoti-morphe-patches](https://github.com/amit-0i/myspoti-morphe-patches) (amit-0i): estructura en la que se basa revera-morphe-patches, según su README.
- [Revera](https://github.com/caruno-git/Revera) (caruno-git): app a la que se aplica el parche.

## Reglas para añadir un parche de otro proyecto

1. **Revisa su licencia** en el repo original. Debe ser GPLv3 o compatible (GPLv3 o posterior, LGPL, MIT, Apache-2.0, BSD). Si no tiene licencia, no se puede copiar: pide permiso al autor. GPLv2 "solo" no es compatible con GPLv3.
2. **Conserva los avisos** de copyright y los encabezados del archivo original.
3. Si cambias el archivo, añade una línea "Modificado por Jhonnyer457 (año): qué cambió".
4. **Una carpeta por app:** `patches/src/main/kotlin/io/github/jhonnyer457/mapatche/patches/<app>/`.
5. **Añade una fila** a la tabla de arriba (parche, app, autor, enlace, licencia, cambios).
6. Menciona el origen en el `changelog` del `MANIFEST.json` de la entrega.

Esto no es asesoría legal. Si dudas de una licencia, no copies el código.

## Encabezado recomendado para cada archivo copiado

```kotlin
/*
 * Mapatche - <nombre del parche> para <app>.
 *
 * Origen: <repo original> de <autor> (<licencia>)
 *   <enlace>
 * Modificado por Jhonnyer457 (<año>): <qué cambió>.
 *
 * Licencia: GNU GPLv3 (ver LICENSE y NOTICE). Créditos completos en CREDITOS.md.
 */
```
