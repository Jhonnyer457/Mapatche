# Ravera-Morphe

Parches de [Morphe](https://github.com/MorpheApp) para [Revera](https://github.com/caruno-git/Revera), el cliente Android de código abierto para Spotify.

Proyecto independiente mantenido por [Jhonnyer457](https://github.com/Jhonnyer457).

## Uso

En Morphe Manager, añade este repositorio como fuente de parches:

```
https://github.com/Jhonnyer457/Ravera-Morphe
```

O descarga el último `patches-*.mpp` desde [Releases](https://github.com/Jhonnyer457/Ravera-Morphe/releases) y cárgalo manualmente.

Paquetes compatibles: `app.revera.dev` (versiones de GitHub Releases) y `app.revera`.

> El APK parchado se firma con otra clave: no se actualiza encima de la Revera original. Hay que desinstalarla antes (se pierden sus datos locales).

## Parches

<!-- PATCHES_START EXPANDED -->
> **[v1.0.0](https://github.com/Jhonnyer457/Ravera-Morphe/releases/tag/v1.0.0)**&nbsp;&nbsp;•&nbsp;&nbsp;`main`&nbsp;&nbsp;•&nbsp;&nbsp;2 patches total
<details open>
<summary>📦 Revera&nbsp;&nbsp;•&nbsp;&nbsp;1 patch</summary>
<br>

| 💊&nbsp;Patch | 📜&nbsp;Description | ⚙️&nbsp;Options |
|----------|----------------|-----------|
| [Spotify branding](#spotify-branding) | Renames Revera to Spotify and replaces the launcher (all color variants), themed, splash, widget and notification icons with the Spotify mark. |  |

</details>

<details open>
<summary>📦 Revera (stable)&nbsp;&nbsp;•&nbsp;&nbsp;1 patch</summary>
<br>

| 💊&nbsp;Patch | 📜&nbsp;Description | ⚙️&nbsp;Options |
|----------|----------------|-----------|
| [Spotify branding](#spotify-branding) | Renames Revera to Spotify and replaces the launcher (all color variants), themed, splash, widget and notification icons with the Spotify mark. |  |

</details>

<!-- PATCHES_END -->

## Cómo se compila (sin PC)

Todo se compila en GitHub Actions. Se sube un `.zip` con un `MANIFEST.json` a la carpeta `entregas/`, el workflow lo valida, aplica los cambios, compila y publica el `.mpp` en Releases. Los detalles están en [`entregas/LEEME.md`](entregas/LEEME.md).

## Créditos

- Basado en [revera-morphe-patches](https://github.com/tomi38/revera-morphe-patches) de **tomi38**, que a su vez se basa en [myspoti-morphe-patches](https://github.com/amit-0i/myspoti-morphe-patches).
- Estructura del proyecto: [morphe-patches-template](https://github.com/MorpheApp/morphe-patches-template) del proyecto Morphe.
- Aplicación objetivo: [Revera](https://github.com/caruno-git/Revera) de caruno-git.

Este proyecto no tiene relación con Spotify, Morphe ni Revera. "Spotify" y su logo son marcas de Spotify AB.

## Licencia

GPLv3. Ver [LICENSE](LICENSE) y [NOTICE](NOTICE).
