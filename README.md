# Mapatche

*Mapa**che** = **ma**pache + **patche** (parche).* Recopilación de parches de [Morphe](https://github.com/MorpheApp) para apps Android, con los créditos de cada autor.

Mantenido por [Jhonnyer457](https://github.com/Jhonnyer457). Parches actuales: ver la tabla de abajo. Autores y orígenes: [CREDITOS.md](CREDITOS.md).

## Uso

En Morphe Manager, añade este repositorio como fuente de parches:

```
https://github.com/Jhonnyer457/Mapatche
```

O descarga el último `patches-*.mpp` desde [Releases](https://github.com/Jhonnyer457/Mapatche/releases) y cárgalo manualmente.

> Una app parchada se firma con otra clave: no se actualiza encima de la original. Hay que desinstalarla antes (se pierden sus datos locales).

## Parches

<!-- PATCHES_START EXPANDED -->
> **[v1.1.0](https://github.com/Jhonnyer457/Mapatche/releases/tag/v1.1.0)**&nbsp;&nbsp;•&nbsp;&nbsp;`main`&nbsp;&nbsp;•&nbsp;&nbsp;2 patches total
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

Todo se compila en GitHub Actions. Se sube un `.zip` con un `MANIFEST.json` a la carpeta `entregas/`, el workflow lo valida, aplica los cambios, compila y publica el `.mpp` en Releases. Detalles en [`entregas/LEEME.md`](entregas/LEEME.md).

## Créditos

Cada parche conserva el crédito de su autor original. La tabla completa, las licencias y las reglas para añadir parches de otros proyectos están en [CREDITOS.md](CREDITOS.md). En resumen:

- **Spotify branding (Revera):** de [revera-morphe-patches](https://github.com/tomi38/revera-morphe-patches) de **tomi38**.
- **Estructura del proyecto:** [morphe-patches-template](https://github.com/MorpheApp/morphe-patches-template) del proyecto Morphe.

Este proyecto no tiene relación con Spotify, Morphe ni con las apps parchadas. Los nombres y logos pertenecen a sus dueños.

## Licencia

GPLv3. Ver [LICENSE](LICENSE) y [NOTICE](NOTICE).
