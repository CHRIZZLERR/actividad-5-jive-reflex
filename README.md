# Actividad 5 - Landing Page con Reflex

## Descripción del proyecto

Este proyecto corresponde a la **Actividad 5: Desarrollo Web con Reflex**.

El objetivo principal fue replicar una landing page profesional utilizando el framework **Reflex**, aplicando conceptos de desarrollo frontend como estructura visual, componentes, botones, diseño responsivo, navegación interna y organización del código.

La página seleccionada como referencia fue **Jive**, una landing page enfocada en facilitar conexiones profesionales mediante códigos QR y mensajes automáticos. En este proyecto se recreó visualmente su diseño principal y también se agregó una página interna de login para cumplir con el requisito de redirección interna.

---

## Página de referencia

La landing page utilizada como modelo fue:

- Página original: https://www.letsjive.io/?ref=landingfolio
- Página en Landingfolio: https://www.landingfolio.com/inspiration/post/jive

---

## Captura de la página de referencia

La siguiente imagen muestra la página utilizada como inspiración para la recreación:

<img width="2493" height="3643" alt="Captura de la página Jive" src="https://github.com/user-attachments/assets/8d916169-a54e-47d1-9949-212c9c94834f" />

---

## Funcionalidades del proyecto

Este proyecto incluye:

- Página principal tipo landing page.
- Header con logo centrado y botones de navegación.
- Sección principal con título, descripción y llamado a la acción.
- Recreación visual de celulares utilizando componentes de Reflex.
- Sección explicativa de funcionamiento en tres pasos.
- Footer con enlaces.
- Botones con redirección interna.
- Página interna de login en la ruta `/login`.
- Diseño basado en la landing page original de Jive.

---

## Tecnologías utilizadas

Para desarrollar este proyecto se utilizaron las siguientes tecnologías:

- Python
- Reflex
- uv
- Git
- GitHub
- Bun, utilizado internamente por Reflex para el frontend

---

## Requerimientos para ejecutar el proyecto

Antes de clonar y ejecutar este proyecto, la computadora debe tener instalado:

1. **Git**  
   Se utiliza para clonar el repositorio desde GitHub.

2. **Python 3.12 o superior**  
   El proyecto fue configurado usando Python 3.12.

3. **uv**  
   Se utiliza para manejar el entorno virtual y las dependencias del proyecto.

4. **Un navegador web moderno**  
   Por ejemplo: Google Chrome, Microsoft Edge, Opera o Firefox.

5. **Conexión a internet**  
   Es necesaria para descargar las dependencias la primera vez que se ejecuta el proyecto.

---

## Instalación de herramientas necesarias

### 1. Instalar Git

Descargar Git desde:

https://git-scm.com/downloads

Después de instalarlo, verificar en la terminal:

```bash
git --version
```

---

### 2. Instalar uv

Si no tienes `uv` instalado, puedes instalarlo desde PowerShell con:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Después de instalarlo, cierra la terminal, abre una nueva y verifica:

```bash
uv --version
```

---

### 3. Instalar Python 3.12 con uv

Para asegurarse de usar Python 3.12, ejecutar:

```bash
uv python install 3.12
```

---

## Cómo clonar el repositorio

Para descargar el proyecto en una computadora, primero se debe abrir una terminal en la carpeta donde se quiere guardar el proyecto.

Por ejemplo, en Windows puede ser en:

```text
Documents
```

o:

```text
Desktop
```

Luego ejecutar:

```bash
git clone https://github.com/CHRIZZLERR/Actividad5-DesarrolloWeb-Reflex.git
```

Después entrar a la carpeta del proyecto:

```bash
cd Actividad5-DesarrolloWeb-Reflex
```

---

## Configuración del proyecto

Una vez dentro de la carpeta del proyecto, se recomienda fijar Python 3.12:

```bash
uv python pin 3.12
```

Luego instalar las dependencias del proyecto:

```bash
uv sync
```

Si ocurre un error relacionado con enlaces internos o archivos del sistema, se puede usar:

```bash
uv sync --link-mode=copy
```

---

## Ejecutar la página en local

Para iniciar el servidor de desarrollo de Reflex, ejecutar:

```bash
uv run reflex run
```

Después de unos segundos, la aplicación estará disponible en el navegador en:

```text
http://localhost:3000
```

---

## Rutas disponibles

El proyecto tiene dos rutas principales.

### Página principal

```text
http://localhost:3000
```

En esta ruta se muestra la landing page replicada de Jive.

### Página de login

```text
http://localhost:3000/login
```

En esta ruta se muestra una página interna de login inspirada en el diseño de Jive.

---

## Redirección interna

El proyecto incluye botones que redirigen a una página interna, no a una página externa.

Los botones que redirigen internamente son:

- Login
- Sign up
- Sign up free
- Start jiving

Todos esos botones llevan a la ruta:

```text
/login
```

Esto cumple con el requisito de tener una redirección interna dentro del proyecto.

---

## Estructura del proyecto

La estructura principal del proyecto es la siguiente:

```text
Actividad5-DesarrolloWeb-Reflex/
│
├── Actividad5_DesarrolloWeb_Reflex/
│   ├── __init__.py
│   └── Actividad5_DesarrolloWeb_Reflex.py
│
├── assets/
│   └── favicon.ico
│
├── .gitignore
├── .python-version
├── LICENSE
├── pyproject.toml
├── README.md
├── rxconfig.py
└── uv.lock
```

---

## Explicación de archivos importantes

### `Actividad5_DesarrolloWeb_Reflex.py`

Es el archivo principal del proyecto. Contiene el código de la landing page, la página de login y el registro de rutas de Reflex.

### `assets/`

Carpeta donde se guardan recursos del proyecto, como el favicon.

### `README.md`

Archivo de documentación del proyecto. Explica cómo instalar, ejecutar y entender el proyecto.

### `pyproject.toml`

Archivo de configuración del proyecto Python. Contiene información sobre el nombre del proyecto, versión y dependencias.

### `uv.lock`

Archivo generado por `uv` para mantener controladas las versiones exactas de las dependencias.

---

## Posibles errores y soluciones

### Error relacionado con `.web` o paquetes del frontend

Si al ejecutar el proyecto aparece un error relacionado con paquetes del frontend, se puede borrar la carpeta `.web` para que Reflex la genere nuevamente:

```bash
cmd /c rmdir /s /q .web
```

Luego ejecutar otra vez:

```bash
uv run reflex run
```

---

### Error relacionado con Bun

Si aparece un error relacionado con Bun o paquetes como `esbuild`, se puede reinstalar Bun ejecutando:

```powershell
powershell -c "irm bun.sh/install.ps1 | iex"
```

Después de instalarlo, cerrar la terminal, abrir una nueva y verificar:

```bash
bun --version
```

Luego correr nuevamente:

```bash
uv run reflex run
```

---

## Cómo trabajar con Git

Antes de comenzar a trabajar en otra computadora, se recomienda ejecutar:

```bash
git pull
```

Esto descarga los cambios más recientes del repositorio.

Después de realizar cambios, se pueden guardar con:

```bash
git status
git add .
git commit -m "Descripcion del cambio realizado"
git push
```

---

## Autor

**Christopher Sánchez**

---

## Conclusión

Este proyecto permitió practicar el desarrollo frontend utilizando Reflex mediante la recreación de una landing page profesional. Además, se trabajó la organización de un proyecto real, el uso de rutas internas, botones de navegación, estructura visual, documentación y control de versiones con Git y GitHub.
