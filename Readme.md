# 🚀 Odoo 14 (Community) – Instalación y Configuración en Windows 11

Guía reproducible y profesional para levantar **Odoo 14 CE** en entorno local sobre Windows 11, con estructura organizada, entorno virtual controlado y checklist de diagnóstico.

---

## 📁 Estructura recomendada (Convención de carpetas)

Centralizamos todo en `C:\exdoo\`:

C:\exdoo
├─ odoo14\ ← raíz del proyecto
│ ├─ odoo14env\ ← entorno virtual (venv)
│ ├─ addons14
│ │ └─ server\ ← repo de Odoo (rama 14.0) renombrado a server
│ ├─ 14ce.conf ← archivo de configuración
│ ├─ start_odoo14.bat ← script de arranque
│ └─ backups\ ← respaldos de base de datos
└─ tools\ ← (opcional) scripts y utilidades

---

# ⚙️ Archivo de configuración recomendado (`14ce.conf`)

Guardar en:
C:\exdoo\odoo14\addons14\server\14ce.conf

Plantilla de desarrollo:

```ini
[options]

; ----------------------
; Seguridad
; ----------------------
admin_passwd = admin_super_password_here

; ----------------------
; Database
; ----------------------
db_host = localhost
db_port = 5432
db_user = odoo14
db_password = odoo14

; ----------------------
; Addons
; ----------------------
addons_path = C:\exdoo\odoo14\addons14\server\odoo\addons,C:\exdoo\odoo14\addons14\server\addons

; ----------------------
; Puertos y logs
; ----------------------
xmlrpc_port = 8069
logfile = C:\exdoo\odoo14\addons14\server\odoo14.log

; ----------------------
; Desarrollo
; ----------------------
workers = 0
max_cron_threads = 1
limit_memory_soft = 2147483648
limit_memory_hard = 2684354560

; ----------------------
; Opciones útiles
; ----------------------
proxy_mode = False
db_maxconn = 64

✅ En desarrollo usamos workers = 0 (single-threaded).
⚠️ En producción se deben configurar workers, proxy (nginx) y systemd.

▶ Script de inicio (start_odoo14.bat)

Ubicación:

C:\exdoo\odoo14\start_odoo14.bat

@echo off

cd /d C:\exdoo\odoo14

REM Forzar UTF-8 en Windows
set PYTHONUTF8=1

REM Activar virtualenv
call odoo14env\Scripts\activate

REM Ir al servidor
cd addons14\server

REM Ejecutar Odoo
python odoo-bin -c 14ce.conf

pause

🟡 Solo la primera vez puedes usar:

python odoo-bin -s -c 14ce.conf

No usar -s después (podrías sobrescribir el archivo).

🔁 Instalación reproducible desde cero (Windows 11)
1️⃣ Pre-requisitos

Instalar:

PostgreSQL (anotar password del usuario postgres)

Microsoft C++ Build Tools
→ seleccionar Desktop development with C++

Python 3.8.20 (recomendado para Odoo 14)

Git for Windows

2️⃣ Crear carpeta raíz
mkdir C:\exdoo
cd C:\exdoo
3️⃣ Clonar Odoo 14
mkdir odoo14
cd odoo14
mkdir addons14
cd addons14
git clone --depth 1 --branch 14.0 https://github.com/odoo/odoo.git server
4️⃣ Crear entorno virtual con Python 3.8
cd C:\exdoo\odoo14
py -3.8 -m venv odoo14env
odoo14env\Scripts\activate
python --version
Debe mostrar 3.8.x

5️⃣ Actualizar herramientas base
python -m pip install --upgrade pip
python -m pip install --upgrade setuptools==58.0.4
python -m pip install --upgrade wheel

⚠️ setuptools==58.0.4 evita incompatibilidades con paquetes antiguos.

6️⃣ Instalar dependencias
cd addons14\server
set PYTHONUTF8=1
pip install -r requirements.txt

🔧 Solución rápida de errores comunes durante pip
| Error                   | Solución                                               |
| ----------------------- | ------------------------------------------------------ |
| distutils.msvc9compiler | Instalar C++ Build Tools                               |
| UnicodeDecodeError      | `set PYTHONUTF8=1`                                     |
| lxml falla              | `pip uninstall lxml` → `pip install lxml==4.6.5`       |
| passlib falla           | `pip uninstall passlib` → `pip install passlib==1.7.4` |
| pip viejo               | `python -m pip install --upgrade pip setuptools wheel` |


🗄 Configurar PostgreSQL

Verificar servicio activo.

Conectarse:

psql -U postgres -h localhost

Crear usuario Odoo:

CREATE USER odoo14 WITH PASSWORD 'odoo14';
ALTER ROLE odoo14 WITH SUPERUSER;

Si usarás postgres, actualiza 14ce.conf.

▶ Arrancar Odoo

Primera vez:

python odoo-bin -s -c 14ce.conf

Arranques normales:

python odoo-bin -c 14ce.conf

Abrir:

http://localhost:8069
🧾 Instalar wkhtmltopdf (Opcional para PDFs)

Descargar:

wkhtmltopdf 0.12.5 (patched Qt, 64-bit Windows)

Agregar a PATH o definir ruta en 14ce.conf.

🛠 Comandos de diagnóstico
Python activo
where python
python -c "import sys; print(sys.executable, sys.version)"
Pip y paquetes
where pip
pip --version
pip show lxml
pip show passlib
pip freeze > requirements.lock

PostgreSQL
pg_isready -h localhost -p 5432
psql -U postgres -h localhost -c "\l"
Logs de Odoo

Revisar:

C:\exdoo\odoo14\addons14\server\odoo14.log

🧨 Problemas comunes y solución directa
❌ ls no reconocido

Usar dir o Git Bash.

❌ ImportError: clock from time

El venv no usa Python 3.8.
Recrear:

py -3.8 -m venv odoo14env

❌ Connection to the database failed

Verificar:

db_host

db_user

db_password

Servicio PostgreSQL activo

💾 Backups
Crear respaldo
pg_dump -U postgres -h localhost -F c -b -v -f C:\exdoo\backups\odoo14_YYYYMMDD.dump dbname
Restaurar

pg_restore -U postgres -h localhost -d dbname -v C:\exdoo\backups\odoo14_YYYYMMDD.dump
🔁 Rebuild limpio del entorno virtual
rmdir /s /q odoo14env
py -3.8 -m venv odoo14env
odoo14env\Scripts\activate
pip install -r requirements.lock
⚡ Checklist rápido (3 minutos)

cd C:\exdoo\odoo14
call odoo14env\Scripts\activate
set PYTHONUTF8=1
cd addons14\server
python odoo-bin -c 14ce.conf

Abrir:

http://localhost:8069

🧠 Buenas prácticas

Generar requirements.lock

Versionar 14ce.conf.example

Mantener addons_custom fuera del core

Guardar logs cuando ocurra un error

Respaldos periódicos

Para producción usar Linux + systemd + nginx

Considerar WSL2 (Ubuntu 22.04) para mayor paridad con servidores Debian

📦 Archivos recomendados en el repo
14ce.conf.example
requirements.lock
start_odoo14.bat
rebuild_venv.bat
README.md
```
