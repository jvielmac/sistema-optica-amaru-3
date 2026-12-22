BEGIN;

-- ============================================================================
-- 0. USUARIOS
-- ============================================================================

INSERT INTO "appAuth_perfilcliente" (id, telefono, avisos_whatsapp, avisos_correo, consentimiento_uso_datos)
VALUES (1, '+56 977770001', false, false, true);

INSERT INTO "appAuth_perfilcliente" (id, telefono, avisos_whatsapp, avisos_correo, consentimiento_uso_datos)
VALUES (2, '+56 977770002', false, false, true);

INSERT INTO "appAuth_perfilcliente" (id, telefono, avisos_whatsapp, avisos_correo, consentimiento_uso_datos)
VALUES (3, '+56 977770005', false, false, true);

INSERT INTO "appAuth_perfilcliente" (id, telefono, avisos_whatsapp, avisos_correo, consentimiento_uso_datos)
VALUES (4, '+56 977770004', false, false, true);

INSERT INTO "appAuth_perfilcliente" (id, telefono, avisos_whatsapp, avisos_correo, consentimiento_uso_datos)
VALUES (5, '+56 977770003', false, false, true);

INSERT INTO "appAuth_usuario" (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined, rut, rol, perfil_cliente_id)
VALUES (1, 'pbkdf2_sha256$1500000$9FGxGajQkZkotq1O3D56d3$2RERJ4Cxv+cVTnPfOBmjfzz+LRMZa4aQ+RGGtYW8DUg=', NULL, false, 'lucia@cliente.com', 'Lucía Fernanda', 'Rojas Muñoz', 'lucia@cliente.com', false, true, '2026-12-22 05:37:54.167971-03', '14100001-2', 'cliente', 1);

INSERT INTO "appAuth_usuario" (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined, rut, rol, perfil_cliente_id)
VALUES (2, 'pbkdf2_sha256$1500000$TWorR1TEaRNOTOTFpN1kQq$mL5ERSxUlVwgiRpL+ESAoe+R04ArWhroZF4nr7vicS8=', NULL, false, 'lucas@cliente.com', 'Lucas Alejandro', 'Soto Contreras', 'lucas@cliente.com', false, true, '2026-12-22 05:37:58.50983-03', '14100002-0', 'cliente', 2);

INSERT INTO "appAuth_usuario" (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined, rut, rol, perfil_cliente_id)
VALUES (3, 'pbkdf2_sha256$1500000$QKdX8GkGnEgmEMgxHZNGwE$Wnyj7InTqxChvgm36Krj08RCnRPeUK1qTRdW03rpq0Q=', NULL, false, 'paula@cliente.com', 'Paula Belén', 'Castillo Sepúlveda', 'paula@cliente.com', false, true, '2026-12-22 05:38:02.968346-03', '14100005-5', 'cliente', 3);

INSERT INTO "appAuth_usuario" (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined, rut, rol, perfil_cliente_id)
VALUES (4, 'pbkdf2_sha256$1500000$Z5A4mqyADsHtwnFn7bfmGD$jDNLAD5YQ+Mb9gDLoNv02tJdloFmHIJMvVvJVUAESO0=', NULL, false, 'tomas@cliente.com', 'Tomás Ignacio', 'Díaz Fuentes', 'tomas@cliente.com', false, true, '2026-12-22 05:38:07.214394-03', '14100004-7', 'cliente', 4);

INSERT INTO "appAuth_usuario" (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined, rut, rol, perfil_cliente_id)
VALUES (5, 'pbkdf2_sha256$1500000$EpA2aeIWbBe1Zk3ONd7qjb$IjwfBuya2E8Sq63Ciig4faFEn9c/9cAefgHrcQqlsPI=', NULL, false, 'elena@cliente.com', 'Elena Sofía', 'Morales Herrera', 'elena@cliente.com', false, true, '2026-12-22 05:38:11.679806-03', '14100003-9', 'cliente', 5);

INSERT INTO "appAuth_usuario" (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined, rut, rol, perfil_cliente_id)
VALUES (6, 'pbkdf2_sha256$1500000$GH53deJu6cglLUNnCLvY99$I8/AFCPgU7XdRASQpqmK/yPkusA64LTGgTrtziu8b64=', NULL, false, 'ventas@gestion.com', 'Bruno Andrés', 'Vargas Araya', 'ventas@gestion.com', false, true, '2026-12-22 05:38:16.378783-03', '14000001-9', 'ventas', NULL);

INSERT INTO "appAuth_usuario" (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined, rut, rol, perfil_cliente_id)
VALUES (7, 'pbkdf2_sha256$1500000$ox2CCIQoQtYqskaOvlL5p1$PxjZcvd9hWklmTJs8eNe2fOsVbQ3glv325aOS9NOkms=', NULL, false, 'ventas2@gestion.com', 'Clara Isabel', 'Núñez Reyes', 'ventas2@gestion.com', false, true, '2026-12-22 05:38:20.602391-03', '14000002-7', 'ventas', NULL);

INSERT INTO "appAuth_usuario" (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined, rut, rol, perfil_cliente_id)
VALUES (8, 'pbkdf2_sha256$1500000$gGE5SwWri6If5cOAQFXby1$Cv17EbcGBKihD9DNf8+sDPhjbtXU6/+qAa1Q2qHwzKE=', NULL, false, 'tecnologo@gestion.com', 'Martín Eduardo', 'Silva Torres', 'tecnologo@gestion.com', false, true, '2026-12-22 05:38:24.913767-03', '14000003-5', 'tecnologo', NULL);

INSERT INTO "appAuth_usuario" (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined, rut, rol, perfil_cliente_id)
VALUES (9, 'pbkdf2_sha256$1500000$s4dy1HmY3kdi77Nw3uroaW$ONycPSK0yJ1DOYTxNYaXSmy+C2ufoUOWZ5pE8eL1Xko=', NULL, true, 'administrador@gestion.com', 'Laura Paz', 'Espinoza Bravo', 'administrador@gestion.com', true, true, '2026-12-22 05:38:29.296694-03', '14000004-3', 'administrador', NULL);

INSERT INTO "appAuth_usuario" (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined, rut, rol, perfil_cliente_id)
VALUES (10, 'pbkdf2_sha256$1500000$5HHvZaXtoMtiZ8SlkE8ZJk$4fngOuPKklh5+1p+3mrPUinIcqm6QnVgguJ+xUY8Hb4=', NULL, true, 'admin_sistema@gestion.com', 'Gabriel Javier', 'Gutiérrez Valenzuela', 'admin_sistema@gestion.com', true, true, '2026-12-22 05:38:33.836707-03', '14000005-1', 'admin_sistema', NULL);

-- ============================================================================
-- ACTUALIZACIÓN DE SECUENCIAS (PostgreSQL)
-- ============================================================================

SELECT pg_catalog.setval('public."appAuth_perfilcliente_id_seq"', 5, true);
SELECT pg_catalog.setval('public."appAuth_usuario_groups_id_seq"', 1, false);
SELECT pg_catalog.setval('public."appAuth_usuario_id_seq"', 10, true);
SELECT pg_catalog.setval('public."appAuth_usuario_user_permissions_id_seq"', 1, false);


-- ============================================================================
-- 1. CONVENIOS (4 registros)
-- ============================================================================
INSERT INTO "appDatos_convenio" (
    id, nombre_institucion, dto_lente_completo, dto_armazones,
    dto_lente_sol, dto_lente_seguridad_neutro, dto_lente_seguridad_graduado
) VALUES
(1, 'Codelco División Chuquicamata', 25, 20, 15, 30, 35),
(2, 'Caja Los Andes',                15, 15, 10, 10, 15),
(3, 'Mutual de Seguridad',           20, 15, 10, 40, 40),
(4, 'Colegio de Profesores',         18, 12, 10, 15, 20);

-- ============================================================================
-- 2. ATRIBUTOS DE ARMAZÓN (5 Colores, 5 Características, 3 Certificaciones)
-- ============================================================================
INSERT INTO "appDatos_atributoarmazon" (id, tipo, valor, valor_extra) VALUES
-- Colores (1-5)
(1,  'Color', 'Negro Mate',   '#1A1A1A'),
(2,  'Color', 'Carey Clásico','#8B4513'),
(3,  'Color', 'Azul Marino',  '#001F3F'),
(4,  'Color', 'Transparente', '#F5F5F5'),
(5,  'Color', 'Rojo Burdeo',  '#800020'),
-- Características (6-10)
(6,  'Característica', 'Ultraliviano',          NULL),
(7,  'Característica', 'Bisagra flexible',      NULL),
(8,  'Característica', 'Puente antideslizante', NULL),
(9,  'Característica', 'Protección lateral',    NULL),
(10, 'Característica', 'Clip-on magnético',     NULL),
-- Certificaciones (11-13)
(11, 'Certificación', 'ANSI Z87.1', 'Alto impacto'),
(12, 'Certificación', 'EN 166',     'Norma europea'),
(13, 'Certificación', 'ISP Chile',  'Registro sanitario');

-- ============================================================================
-- 3. TRATAMIENTOS DE CRISTAL
-- ============================================================================
INSERT INTO "appDatos_tratamientocristal" (id, nombre_tratamiento, precio) VALUES
(1, 'Antirreflejo Estándar',  15000),
(2, 'Filtro Luz Azul',        22000),
(3, 'Fotocromático',          45000),
(4, 'Antirrayas Reforzado',   12000),
(5, 'Polarizado UV400',       35000);

-- ============================================================================
-- 4. DOCUMENTOS E IMÁGENES DE CATÁLOGO (Cloudinary public_ids de ejemplo)
-- ============================================================================
INSERT INTO "appDatos_documento" (id, archivo, fecha_documento) VALUES
(1, 'documentos/receta_ot_1001.pdf',       NOW() - INTERVAL '20 days'),
(2, 'documentos/receta_ot_1002.pdf',       NOW() - INTERVAL '10 days'),
(3, 'documentos/receta_ot_1003.pdf',       NOW() - INTERVAL '5 days'),
(4, 'documentos/receta_ot_1004.pdf',       NOW() - INTERVAL '4 days'),
(5, 'documentos/firma_entrega_1.png',      NOW() - INTERVAL '12 days'),
(6, 'documentos/firma_cotizacion_1.png',   NOW() - INTERVAL '19 days'),
(7, 'documentos/firma_cotizacion_2.png',   NOW() - INTERVAL '9 days'),
(8, 'documentos/evidencia_posventa_1.jpg', NOW() - INTERVAL '3 days'),
(9, 'documentos/evidencia_posventa_2.jpg', NOW() - INTERVAL '2 days');

INSERT INTO "appDatos_imagencatalogo" (id, archivo) VALUES
(1, 'catalogo/opticos_1.jpg'),
(2, 'catalogo/optico2_2.jpg'),
(3, 'catalogo/opticos_3.jpg'),
(16, 'catalogo/seguridad_3.jpg'),
(31, 'catalogo/sol_3.jpg');

-- ============================================================================
-- 5. CATÁLOGO DE ARMAZONES (15 Ópticos, 15 De seguridad, 10 De sol = 40 total)
-- ============================================================================
INSERT INTO "appDatos_catalogoarmazones" (id, marca, modelo, tipo_armazon, material, precio) VALUES
-- 15 Ópticos (IDs 1-15)
(1,  'Ray-Ban',    'RX5154 Clubmaster', 'Ópticos', 'Acetato',     125000),
(2,  'Ray-Ban',    'RX5228 Classic',    'Ópticos', 'Acetato',     115000),
(3,  'Oakley',     'OX8046 Airdrop',    'Ópticos', 'O-Matter',    135000),
(4,  'Oakley',     'OX8156 Holbrook',   'Ópticos', 'O-Matter',    129000),
(5,  'Vogue',      'VO5235 Square',     'Ópticos', 'Acetato',      85000),
(6,  'Vogue',      'VO4106 Metal',      'Ópticos', 'Metal',        89000),
(7,  'Carrera',    'CA8855 Sport',      'Ópticos', 'Poliamida',   105000),
(8,  'Emporio',    'EA3115 Urban',      'Ópticos', 'Acetato',     118000),
(9,  'Lacoste',    'L2850 Slim',        'Ópticos', 'TR90',         95000),
(10, 'Polo',       'PH2083 Vintage',    'Ópticos', 'Acetato',     110000),
(11, 'Guess',      'GU2712 Modern',     'Ópticos', 'Metal',        78000),
(12, 'Timberland', 'TB1650 Earth',      'Ópticos', 'Bio-Acetato',  92000),
(13, 'Flexon',     'FL600 Titanium',    'Ópticos', 'Titanio',     145000),
(14, 'Silhouette', 'SL5515 Rimless',    'Ópticos', 'Titanio',     195000),
(15, 'OptiLine',   'OL102 Basic',       'Ópticos', 'TR90',         45000),

-- 15 De seguridad (IDs 16-30)
(16, '3M',       'SecureFit 400X',   'De seguridad', 'Policarbonato', 35000),
(17, '3M',       'ZT200 Rx',         'De seguridad', 'Nylon',         58000),
(18, '3M',       'Virtua CCS',       'De seguridad', 'Policarbonato', 28000),
(19, 'Uvex',     'Genesis S3200',    'De seguridad', 'Policarbonato', 48000),
(20, 'Uvex',     'Pheos Guard',      'De seguridad', 'Poliamida',     52000),
(21, 'Uvex',     'RX Gravity Zero',  'De seguridad', 'TR90',          75000),
(22, 'Bollé',    'Rush+ Safety',     'De seguridad', 'Policarbonato', 39000),
(23, 'Bollé',    'Tracker II',       'De seguridad', 'Nylon',         62000),
(24, 'Bollé',    'B808 Rx',          'De seguridad', 'TR90',          79000),
(25, 'MSA',      'Sierra Pro',       'De seguridad', 'Policarbonato', 42000),
(26, 'MSA',      'Altimeter Dual',   'De seguridad', 'Nylon',         55000),
(27, 'Wiley X',  'WX Saber',         'De seguridad', 'Triloid Nylon', 95000),
(28, 'Wiley X',  'WX Contour',       'De seguridad', 'Triloid Nylon', 88000),
(29, 'Steelpro', 'K2 Optico',        'De seguridad', 'Policarbonato', 32000),
(30, 'Steelpro', 'Spy Flex',         'De seguridad', 'TR90',          36000),

-- 10 De sol (IDs 31-40)
(31, 'Ray-Ban',    'RB3025 Aviator',     'De sol', 'Metal',     149000),
(32, 'Ray-Ban',    'RB2140 Wayfarer',    'De sol', 'Acetato',   145000),
(33, 'Oakley',     'OO9102 Holbrook',    'De sol', 'O-Matter',  155000),
(34, 'Oakley',     'OO9406 Sutro',       'De sol', 'O-Matter',  169000),
(35, 'Polaroid',   'PLD2053 Classic',    'De sol', 'Metal',      65000),
(36, 'Polaroid',   'PLD6069 Active',     'De sol', 'Poliamida',  59000),
(37, 'Hawkers',    'One Polarized',      'De sol', 'TR90',       42000),
(38, 'Carrera',    'CA1001 Champion',    'De sol', 'Optyl',     119000),
(39, 'Arnette',    'AN4202 Fastball',    'De sol', 'Nylon',      89000),
(40, 'Maui Jim',   'MJ407 Ho''okipa',    'De sol', 'Grilamid',  210000);

-- Relación M2M: Atributos de Armazones (colores, características y certificaciones)
INSERT INTO "appDatos_catalogoarmazones_atributos" (catalogoarmazones_id, atributoarmazon_id) VALUES
-- Ópticos
(1, 1), (1, 6), (2, 2), (2, 7), (3, 3), (3, 6), (4, 1), (4, 8), (5, 5), (5, 6),
(6, 4), (6, 7), (7, 1), (7, 8), (8, 2), (8, 7), (9, 3), (9, 6), (10, 2), (10, 7),
(11, 5), (11, 6), (12, 2), (12, 8), (13, 1), (13, 6), (14, 4), (14, 6), (15, 1), (15, 10),
-- Seguridad (incluyen certificaciones 11, 12, 13 y protección lateral 9)
(16, 1), (16, 9), (16, 11), (17, 3), (17, 9), (17, 11), (18, 4), (18, 9), (18, 13),
(19, 1), (19, 9), (19, 11), (20, 3), (20, 9), (20, 12), (21, 1), (21, 6), (21, 12),
(22, 4), (22, 9), (22, 12), (23, 1), (23, 9), (23, 12), (24, 3), (24, 9), (24, 11),
(25, 1), (25, 9), (25, 11), (26, 4), (26, 9), (26, 13), (27, 1), (27, 9), (27, 11),
(28, 3), (28, 9), (28, 11), (29, 1), (29, 9), (29, 13), (30, 4), (30, 8), (30, 13),
-- De sol
(31, 1), (31, 6), (32, 2), (32, 7), (33, 1), (33, 8), (34, 3), (34, 8), (35, 1), (35, 6),
(36, 5), (36, 8), (37, 1), (37, 6), (38, 2), (38, 7), (39, 3), (39, 8), (40, 1), (40, 6);

-- Relación M2M: Imágenes de Catálogo
INSERT INTO "appDatos_catalogoarmazones_imagenes" (catalogoarmazones_id, imagencatalogo_id)
SELECT id, CASE
    WHEN tipo_armazon = 'Ópticos' THEN 1
    WHEN tipo_armazon = 'De seguridad' THEN 2
    ELSE 3
END
FROM "appDatos_catalogoarmazones";

-- ============================================================================
-- 6. ENTREGAS
-- ============================================================================
INSERT INTO "appDatos_entrega" (
    id, rut_receptor, nombre_receptor, receptor_es_titular,
    firma_id, fecha_de_entrega, prueba_vision, observaciones
) VALUES
(1, '12.345.678-5', 'Juan Pérez González', TRUE, 5, CURRENT_DATE - INTERVAL '12 days', TRUE, 'Cliente conforme con la prueba de visión.');

-- ============================================================================
-- 7. ÓRDENES DE TRABAJO (5 órdenes para los 3 clientes)
-- Cliente 1 tiene OT 1 (retirada, tendrá posventa) y OT 4
-- Cliente 2 tiene OT 2 (con convenio) y OT 5
-- Cliente 3 tiene OT 3 (con convenio)
-- ============================================================================
INSERT INTO "appDatos_ordentrabajo" (
    id, numero_orden, receta_id, receta_es_externa, proposito_lentes,
    tipo_cristal, estado, laboratorio, observaciones, cliente_id, entrega_id
) VALUES
(1, 1001, 1, FALSE, 'Uso diario y lectura',       'Monofocales',  'Lentes retirados',     'Lab Óptico Norte',  'Entregado sin novedades.',                1, 1),
(2, 1002, 2, TRUE,  'Trabajo en faena minera',    'Bifocales',    'En montaje',           'Lab Seguridad Pro', 'Requiere certificación ANSI Z87.1.',      2, NULL),
(3, 1003, 3, FALSE, 'Conducción y oficina',       'Multifocales', 'Cotización Pendiente', NULL,                'Esperando aprobación de convenio.',       3, NULL),
(4, 1004, 4, FALSE, 'Protección solar graduada',  'Monofocales',  'Listo para retiro',    'Lab Óptico Norte',  'Avisar por WhatsApp al cliente.',         1, NULL),
(5, 1005, NULL, FALSE, 'Lente de sol sin receta', 'Sin Receta',   'Enviado a taller',     'Taller Central',    'Solo ajuste de plaquetas y polarizado.',  2, NULL);

-- ============================================================================
-- 8. SOLICITUDES DE CONVENIO (2 solicitudes para OT 2 y OT 3)
-- ============================================================================
INSERT INTO "appDatos_solicitudconvenio" (
    id, convenio_id, fecha_resolucion, estado, observaciones, resuelto_por_id
) VALUES
(1, 1, NOW() - INTERVAL '8 days', 'Aprobado',  'Credencial Codelco verificada correctamente.', 4),
(2, 2, NULL,                      'Pendiente', 'En espera de certificado de afiliación Caja Los Andes.', NULL);

-- ============================================================================
-- 9. COTIZACIONES (5 cotizaciones, una por cada OT; OT 2 y OT 3 con convenio)
-- ============================================================================
INSERT INTO "appDatos_cotizacion" (
    id, fecha_de_envio, orden_trabajo_id, armazon_id, precio_cristal,
    vendedor_id, cantidad, monto_cubierto_convenio, aceptada, firma_id,
    estado, solicitud_convenio_id
) VALUES
(1, NOW() - INTERVAL '19 days', 1,  1, 45000, 4, 1,     0, TRUE,  6,    'Pago aprobado', NULL),
(2, NOW() - INTERVAL '9 days',  2, 17, 65000, 4, 1, 43050, TRUE,  7,    'Pago aprobado', 1),
(3, NOW() - INTERVAL '4 days',  3,  3, 85000, 4, 1, 33000, FALSE, NULL, 'Enviada',       2),
(4, NOW() - INTERVAL '3 days',  4, 31, 55000, 4, 1,     0, TRUE,  NULL, 'Pago aprobado', NULL),
(5, NOW() - INTERVAL '2 days',  5, 33, 25000, 4, 1,     0, TRUE,  NULL, 'Pago aprobado', NULL);

-- Relación M2M: Tratamientos de cristal en cotizaciones
INSERT INTO "appDatos_cotizacion_tratamientos_cristal" (cotizacion_id, tratamientocristal_id) VALUES
(1, 1), (1, 2),
(2, 4),
(3, 1), (3, 3),
(4, 5),
(5, 5);

-- ============================================================================
-- 10. ÓRDENES DE POSVENTA (3 órdenes para los 3 clientes)
-- OPV 1 pertenece al Cliente 1 y referencia a su OT 1 (producto_id = 1)
-- ============================================================================
INSERT INTO "appDatos_ordenpostventa" (
    id, numero_orden, estado, cliente_id, producto_id, motivo,
    descripcion_desperfecto, accion_realizada, laboratorio, entrega_id
) VALUES
(1, 2001, 'Garantía aprobada',  1, 1, 'Desprendimiento de antirreflejo', 'El cristal derecho presenta manchas en la capa antirreflejo a las 2 semanas de uso.', 'Reposición de cristal derecho por garantía.', 'Lab Óptico Norte', NULL),
(2, 2002, 'Solicitud recibida', 2, 1, 'Bisagra suelta',                  'El brazo izquierdo se aflojó y no mantiene firmeza.',                                '',                                            NULL,               NULL),
(3, 2003, 'Garantía rechazada', 3, 2, 'Armazón quebrado',                'Fractura en el puente nasal del armazón.',                                           'Se informa al cliente que no cubre daño físico.', 'Taller Central', NULL);

-- Imágenes asociadas a las posventas
INSERT INTO "appDatos_ordenpostventa_imagenes_producto" (ordenpostventa_id, documento_id) VALUES
(1, 8),
(3, 9);

-- ============================================================================
-- 11. EVALUACIONES DE POSVENTA
-- ============================================================================
INSERT INTO "appDatos_evaluacionpostventa" (
    id, orden_postventa_id, descripcion_falla, evaluacion_taller,
    aplica_garantia, aplica_mal_uso, resultado_evaluacion, fecha, evaluado_por_id
) VALUES
(1, 1, 'Falla de adherencia en capa antirreflejo.', 'Defecto de fábrica confirmado en laboratorio.', TRUE,  FALSE, 'Aprobado cambio de cristal sin costo.', NOW() - INTERVAL '2 days', 4),
(2, 3, 'Quebradura limpia en puente de acetato.',   'Evidencia de golpe o aplastamiento externo.', FALSE, TRUE,  'Rechazado por mal uso. Se ofrece descuento en armazón nuevo.', NOW() - INTERVAL '1 day', 4);

-- ============================================================================
-- 12. REGISTRO DE ESTADOS (Historial de cambios)
-- ============================================================================
INSERT INTO "appDatos_registroestado" (id, estado, fecha, modelo_objeto, pk_objeto) VALUES
(1, 'Solicitud recibida', NOW() - INTERVAL '20 days', 'appdatos.ordentrabajo',      1),
(2, 'Lentes retirados',   NOW() - INTERVAL '12 days', 'appdatos.ordentrabajo',      1),
(3, 'En montaje',         NOW() - INTERVAL '7 days',  'appdatos.ordentrabajo',      2),
(4, 'Aprobado',           NOW() - INTERVAL '8 days',  'appdatos.solicitudconvenio', 1),
(5, 'Garantía aprobada',  NOW() - INTERVAL '2 days',  'appdatos.ordenpostventa',    1);

-- ============================================================================
-- ACTUALIZACIÓN DE SECUENCIAS (PostgreSQL)
-- ============================================================================
SELECT setval(pg_get_serial_sequence('"appDatos_convenio"', 'id'),            (SELECT MAX(id) FROM "appDatos_convenio"));
SELECT setval(pg_get_serial_sequence('"appDatos_atributoarmazon"', 'id'),     (SELECT MAX(id) FROM "appDatos_atributoarmazon"));
SELECT setval(pg_get_serial_sequence('"appDatos_tratamientocristal"', 'id'),  (SELECT MAX(id) FROM "appDatos_tratamientocristal"));
SELECT setval(pg_get_serial_sequence('"appDatos_documento"', 'id'),           (SELECT MAX(id) FROM "appDatos_documento"));
SELECT setval(pg_get_serial_sequence('"appDatos_imagencatalogo"', 'id'),      (SELECT MAX(id) FROM "appDatos_imagencatalogo"));
SELECT setval(pg_get_serial_sequence('"appDatos_catalogoarmazones"', 'id'),   (SELECT MAX(id) FROM "appDatos_catalogoarmazones"));
SELECT setval(pg_get_serial_sequence('"appDatos_entrega"', 'id'),             (SELECT MAX(id) FROM "appDatos_entrega"));
SELECT setval(pg_get_serial_sequence('"appDatos_ordentrabajo"', 'id'),        (SELECT MAX(id) FROM "appDatos_ordentrabajo"));
SELECT setval(pg_get_serial_sequence('"appDatos_solicitudconvenio"', 'id'),   (SELECT MAX(id) FROM "appDatos_solicitudconvenio"));
SELECT setval(pg_get_serial_sequence('"appDatos_cotizacion"', 'id'),          (SELECT MAX(id) FROM "appDatos_cotizacion"));
SELECT setval(pg_get_serial_sequence('"appDatos_ordenpostventa"', 'id'),      (SELECT MAX(id) FROM "appDatos_ordenpostventa"));
SELECT setval(pg_get_serial_sequence('"appDatos_evaluacionpostventa"', 'id'), (SELECT MAX(id) FROM "appDatos_evaluacionpostventa"));
SELECT setval(pg_get_serial_sequence('"appDatos_registroestado"', 'id'),      (SELECT MAX(id) FROM "appDatos_registroestado"));

COMMIT;