# Sistema de Óptica Amaru

Este es el repositorio principal del sistema desarrollado para Óptica Amaru.


## Configuración inicial

1. Crea un nuevo ambiente virtual. Reemplaza `python` por `py` en caso de error si estas en Windows.

```
python -m venv .venv
```

2. Activa el ambiente virtual. Debes hacer esto cada vez que necesites usar Django.

```
.\.venv\Scripts\activate
```

3. Instala los paquetes necesarios.

```
pip install -r requirements.txt
```

4. Configura las variables de entorno:

```
# Para PostgreSQL. Si no se configura se usará SQLite como base de datos
DB_SETTINGS=postgres://<user>:<contraseña>@localhost:5433/<nombre_db>

# Credenciales de Cloudinary. Las imagenes solo se ven si se configura esto.
CLOUDINARY_CLOUD_NAME=<...>
CLOUDINARY_API_KEY=<...>
CLOUDINARY_API_SECRET=<...>
```

5. Ejecuta las migraciones.

```
python manage.py migrate
```

Luego puedes ejecutar la aplicación con `python manage.py runserver` y acceder a ella en `localhost:8000/usuarios/` o
`localhost:8000/gestion/`.


## Importación de datos iniciales

Este comando importará los datos iniciales y usuarios de ejemplo:

```
python manage.py loaddata datos_iniciales.json
```

O alternativamente puedes ejecutar `poblar_datos.sql` en la base de datos para poblar solo los datos iniciales.


## Credenciales de ejemplo

| Nombre de usuario | Contraseña | Rol |
| --- | --- | --- |
| lucia@cliente.com | ClienteUser123 | Cliente |
| lucas@cliente.com | ClienteUser123 | Cliente |
| elena@cliente.com | ClienteUser123 | Cliente |
| tomas@cliente.com | ClienteUser123 | Cliente |
| paula@cliente.com | ClienteUser123 | Cliente |
| ventas1@gestion.com | GestionUser123 | Ventas |
| ventas2@gestion.com | GestionUser123 | Ventas |
| tecnologo@gestion.com | GestionUser123 | Tecnólogo Médico |
| administrador@gestion.com | GestionUser123 | Administrador |
| admin_sistema@gestion.com | GestionUser123 | Administrador de Sistema |

Puedes usar el comando `crear_usuario` para crear usuarios desde la línea de comandos. Ejecuta `python manage.py crear_usuario` para más información sobre como usarlo.