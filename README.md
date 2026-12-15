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

O alternativamente puedes ejecutar `poblar.sql` en la base de datos.


## Credenciales de ejemplo

## Usuario

| ID | Nombre | RUT (`username`) | Email | Teléfono |
| --- | --- | --- | --- | --- |
| 1 | Camila Rojas | `13.111.111-8` | `camila@user.com` | `+56 9 8123 4567` |
| 2 | Rodrigo Morales | `13.245.678-K` | `rodrigo@user.com` | `+56 9 7234 5678` |
| 3 | Patricia Muñoz | `13.456.789-9` | `patricia@user.com` | `+56 9 6345 6789` |
| 4 | Felipe Araya | `13.876.543-1` | `felipe@user.com` | `+56 9 5456 7890` |

Contraseña para todas las cuentas: `UserCliente123`

## Gestión

| ID | Nombre | `username` | RUT | Rol | Email |
| --- | --- | --- | --- | --- | --- |
| 1 | Daniela Fuentes | `ventas` | `12.345.678-5` | `ventas` | `ventas@gestion.com` |
| 2 | Sebastián Paredes | `tecnologo` | `12.111.111-K` | `tecnologo` | `tecnologo@gestion.com` |
| 3 | Andrea Valdés | `administrador` | `12.222.222-5` | `administrador` | `administrador@gestion.com` |
| 4 | Matías Carrasco | `admin_sistema` | `12.555.555-1` | `admin_sistema` | `admin_sistema@gestion.com` |

Contraseña para todas las cuentas: `UserGestion123`

Puedes crear usuarios de gestión usando el comando `crear_user_gestion`. Ingresa `python manage.py crear_user_gestion --help`
para información sobre como usarlo.