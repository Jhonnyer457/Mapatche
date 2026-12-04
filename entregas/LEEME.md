# Entregas

Sube aquí un `.zip` por entrega (Add file → Upload files → *Commit directly to the main branch*). GitHub Actions lo valida, aplica los cambios, compila y publica el `.mpp` en Releases.

## Qué lleva el zip

- `MANIFEST.json` en la raíz del zip (o dentro de una única carpeta).
- Los archivos nuevos o modificados, con su ruta relativa a la raíz del repo (por ejemplo `patches/src/main/kotlin/.../SpotifyBrandingPatch.kt`).

## Formato del MANIFEST.json

```json
{
  "entrega": 2,
  "version": "1.0.1",
  "tipo": "incremental",
  "titulo": "Texto corto de una línea",
  "changelog": {
    "anadido": ["Algo nuevo"],
    "cambiado": ["Algo que cambió"],
    "corregido": ["Algo que se arregló"]
  },
  "eliminar": [
    "ruta/de/un/archivo/que/sobra.kt",
    "ruta/de/una/carpeta"
  ]
}
```

- `entrega`: siempre la anterior + 1 (la última aplicada está en `ESTADO.json`).
- `version`: X.Y.Z y mayor que la actual.
- `tipo`: `incremental` copia sobre lo que ya hay. `completa` reemplaza todo el proyecto por el contenido del zip.
- `changelog`: al menos un cambio en alguna lista.
- `eliminar`: opcional. Archivos o carpetas a borrar antes de copiar.

## Reglas

- No se pueden tocar `.github/`, `entregas/` ni `.git/` desde un zip.
- `LICENSE` (GPLv3) y `NOTICE` deben seguir existiendo.
- Si algo falla, no se guarda nada en el repo: abre la ejecución en la pestaña **Actions**, mira el resumen y sube el zip corregido con otro nombre.
- Los zips ya aplicados se quedan aquí como historial.
