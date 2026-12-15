#!/usr/bin/env bash
# exit on error
set -o errexit

crear_user_gestion () {
    python manage.py crear_personal --usuario $1 --rut $2 --nombre $3 --apellido $4 --rol $5 <<END
$6
$6
END
}

pip install -r requirements.txt

python manage.py flush --no-input

python manage.py collectstatic --no-input

# (crear_user_gestion amaruAdmin 22.000.101-6 Ana Rojas administrador HolaAdmin123) || true
# (crear_user_gestion amaruVentas 22.000.102-4 Diana Rojas ventas HolaVentas123) || true
# (crear_user_gestion amaruTecno 22.000.103-2 Pedro Rojas tecnologo HolaTecno123) || true
# (crear_user_gestion amaruSistema 22.000.104-0 Carlos Rojas admin_sistema HolaSistema123) || true

python manage.py migrate

python manage.py loaddata datos_iniciales.json