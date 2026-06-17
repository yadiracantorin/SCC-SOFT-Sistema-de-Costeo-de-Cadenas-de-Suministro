# SCC-SOFT v4 — Cómo generar el .EXE

## Estructura de archivos

```
scc_soft/
├── main.py               ← Lanzador Python
├── SCC_SOFT.spec         ← Configuración PyInstaller
├── CONSTRUIR_EXE.bat     ← Script automático (doble clic)
├── INSTRUCCIONES.md      ← Este archivo
└── app/
    └── SCC_SOFT_v4.html  ← Tu aplicación
```

## Requisitos previos

- **Python 3.9 o superior** — https://www.python.org/downloads/
  - ⚠ Durante la instalación: marcar **"Add Python to PATH"**
- **Windows 10/11**

## Opción A — Automático (recomendado)

1. Abre la carpeta `scc_soft`
2. Doble clic en `CONSTRUIR_EXE.bat`
3. Espera 1-3 minutos
4. El `.exe` aparece en `dist/SCC_SOFT_v4.exe`

## Opción B — Manual (cmd)

```cmd
cd ruta\a\scc_soft
pip install pywebview pyinstaller
pyinstaller --noconfirm SCC_SOFT.spec
```

## Por qué el .exe no será marcado como virus

- **UPX desactivado** — la compresión UPX es la causa #1 de falsos positivos
- **`console=False`** — sin ventana negra, comportamiento de app normal
- **Sin ofuscación** — código limpio = menor sospecha
- **pywebview** es una librería conocida y legítima

## Si el antivirus lo marca de todas formas

Es un falso positivo común con PyInstaller. Opciones:

1. **Enviar para análisis**: La mayoría de antivirus tienen un botón
   "Reportar falso positivo" en su sitio web
2. **Excluir la carpeta `dist/`** en la configuración del antivirus
3. **Firmar digitalmente** el exe con un certificado de código
   (elimina el aviso de SmartScreen de Windows definitivamente)

## Distribuir a otros usuarios

El archivo `dist/SCC_SOFT_v4.exe` es **portátil** — no requiere
instalación. Solo copiarlo y ejecutarlo con doble clic.
