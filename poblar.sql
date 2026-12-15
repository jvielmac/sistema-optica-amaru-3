BEGIN;
/*
--- ========= Clientes ========= ---

-- =============================================================================
-- 1. USUARIOS DE DJANGO (auth_user)
-- =============================================================================
INSERT INTO auth_user (
    id, password, last_login, is_superuser, username,
    first_name, last_name, email, is_staff, is_active, date_joined
) VALUES
(1, 'pbkdf2_sha256$1500000$ZneehiDknGAmPF2yNXWyuj$1me5pKMOsiaJ+AI+kF6Zg+ld/UG0NPTbL9aSJsLH1jk=', NULL, FALSE, '13.111.111-8', 'Camila',   'Rojas',   'camila@user.com',   FALSE, TRUE, '2026-08-01 10:00:00-03'),
(2, 'pbkdf2_sha256$1500000$bGTmxbEaAOdOrlMHCfs9vC$slZInxkAM0c4LJEtSO5xhl+WlPmXI0042SyzTLysEOc=', NULL, FALSE, '13.245.678-K', 'Rodrigo',  'Morales', 'rodrigo@user.com',  FALSE, TRUE, '2026-08-05 11:30:00-03'),
(3, 'pbkdf2_sha256$1500000$7jUZPi8uDEJU97crXHjyMw$kubOJNoXT4OQhuLTG0qBDc+obYflwMUmP4Okggnayfs=', NULL, FALSE, '13.456.789-9', 'Patricia', 'Muñoz',   'patricia@user.com', FALSE, TRUE, '2026-07-10 09:15:00-03'),
(4, 'pbkdf2_sha256$1500000$t5LRU78jdYmTpHcIhf448t$SR9q3ydsjnF4ewynJhZHnBFL1BhD1j9EfdefW1T+0oU=', NULL, FALSE, '13.876.543-1', 'Felipe',   'Araya',   'felipe@user.com',   FALSE, TRUE, '2026-06-05 14:45:00-03');

-- =============================================================================
-- 2. CLIENTES ("appUsuarios_cliente")
-- =============================================================================
INSERT INTO "appUsuarios_cliente" (
    id, usuario_id, rut, telefono,
    avisos_whatsapp, avisos_correo, fecha_consentimiento, creado
) VALUES
(1, 1, '13.111.111-8', '+56 9 8123 4567', TRUE,  TRUE,  '2026-08-01 10:05:00-03', '2026-08-01 10:05:00-03'),
(2, 2, '13.245.678-K', '+56 9 7234 5678', TRUE,  FALSE, '2026-08-05 11:35:00-03', '2026-08-05 11:35:00-03'),
(3, 3, '13.456.789-9', '+56 9 6345 6789', FALSE, TRUE,  '2026-07-10 09:20:00-03', '2026-07-10 09:20:00-03'),
(4, 4, '13.876.543-1', '+56 9 5456 7890', TRUE,  TRUE,  '2026-06-05 14:50:00-03', '2026-06-05 14:50:00-03');

-- =============================================================================
-- 3. SINCRONIZAR SECUENCIAS EN POSTGRESQL
-- =============================================================================
SELECT setval(pg_get_serial_sequence('auth_user', 'id'), (SELECT MAX(id) FROM auth_user));
SELECT setval(pg_get_serial_sequence('"appUsuarios_cliente"', 'id'), (SELECT MAX(id) FROM "appUsuarios_cliente"));


--- ========= Usuarios de Gestión ========= ---

-- =============================================================================
-- 1. USUARIOS DE DJANGO (auth_user)
-- Reemplaza 'HASH_DE_USERGESTION123' por el hash generado con make_password()
-- =============================================================================
INSERT INTO auth_user (
    id, password, last_login, is_superuser, username,
    first_name, last_name, email, is_staff, is_active, date_joined
) VALUES
(5, 'pbkdf2_sha256$1500000$DTre9xI7U292OtwsyN1BiV$PcMwr8PRivXyBb8YvKBqbrnluR1ide1m/cc9ONENQaw=', NULL, FALSE, 'ventas',        'Daniela',  'Fuentes',  'ventas@gestion.com',        FALSE, TRUE, '2026-06-01 09:00:00-03'),
(6, 'pbkdf2_sha256$1500000$IgaJHkNc53tNNgybknR5nv$LnZfh2fAFoey6XpDxViGby6mSUS980ZyERoFq2jNL+Y=', NULL, FALSE, 'tecnologo',     'Sebastián','Paredes',  'tecnologo@gestion.com',     FALSE, TRUE, '2026-06-01 09:05:00-03'),
(7, 'pbkdf2_sha256$1500000$VqWCpaJshCcsnj8uOlL5Rb$4hADyYmMyJdbM/iOiHwU7bWlvOyLFWKGjKtjdF7lNCc=', NULL, FALSE, 'administrador', 'Andrea',   'Valdés',   'administrador@gestion.com', TRUE,  TRUE, '2026-06-01 09:10:00-03'),
(8, 'pbkdf2_sha256$1500000$rzzDhOr3i4DUThScMB4XyQ$8QN/YLDIfsZBJ+ULpCRZT415v7Rvk9A9LdxoaJeLAks=', NULL, TRUE,  'admin_sistema', 'Matías',   'Carrasco', 'admin_sistema@gestion.com', TRUE,  TRUE, '2026-06-01 09:15:00-03');

-- =============================================================================
-- 2. PERSONAL DE GESTIÓN ("appGestion_usuariogestion")
-- =============================================================================
INSERT INTO "appGestion_usuariogestion" (
    id, usuario_id, rut, rol
) VALUES
(1, 5, '12.345.678-5', 'ventas'),
(2, 6, '12.111.111-K', 'tecnologo'),
(3, 7, '12.222.222-5', 'administrador'),
(4, 8, '12.555.555-1', 'admin_sistema');

-- =============================================================================
-- 3. SINCRONIZAR SECUENCIAS EN POSTGRESQL
-- =============================================================================
SELECT setval(pg_get_serial_sequence('auth_user', 'id'), (SELECT MAX(id) FROM auth_user));
SELECT setval(pg_get_serial_sequence('"appGestion_usuariogestion"', 'id'), (SELECT MAX(id) FROM "appGestion_usuariogestion"));

*/

--- ========= appDatos ========= ---

-- =============================================================================
-- 1. CONVENIOS (5 registros)
-- =============================================================================
INSERT INTO "appDatos_convenio" (
    id, nombre_institucion, dto_lente_completo, dto_armazones,
    dto_lente_sol, dto_lente_seguridad_neutro, dto_lente_seguridad_graduado
) VALUES
(1, 'Codelco División Chuquicamata', 25, 20, 15, 30, 35),
(2, 'Caja de Compensación Los Andes', 20, 15, 10, 15, 20),
(3, 'Mutual de Seguridad CChC', 15, 10, 10, 40, 45),
(4, 'BancoEstado Convenio Funcionarios', 30, 25, 20, 15, 20),
(5, 'Asociación Chilena de Seguridad (ACHS)', 18, 15, 12, 35, 40);

-- =============================================================================
-- 2. CERTIFICACIONES (6 registros)
-- =============================================================================
INSERT INTO "appDatos_certificacion" (id, nombre_certificacion) VALUES
(1, 'ANSI Z87.1+ Alto Impacto'),
(2, 'EN 166 Protección Ocular Europea'),
(3, 'UV400 Protección Ultravioleta Total'),
(4, 'ISO 12312-1 Lentes de Sol'),
(5, 'ISP Registro Óptico Chile'),
(6, 'CSA Z94.3 Seguridad Industrial');

-- =============================================================================
-- 3. COLORES DE ARMAZÓN (8 registros)
-- =============================================================================
INSERT INTO "appDatos_colorarmazon" (id, nombre_color, codigo_hex) VALUES
(1, 'Negro Mate', '#1C1C1C'),
(2, 'Carey Habana', '#6B4226'),
(3, 'Azul Marino', '#1B365D'),
(4, 'Dorado Cepillado', '#C5A059'),
(5, 'Plata Titanio', '#A7ADB5'),
(6, 'Cristal Transparente', '#E8ECEF'),
(7, 'Verde Oliva', '#4B5320'),
(8, 'Burdeo Satinado', '#722F37');

-- =============================================================================
-- 4. CARACTERÍSTICAS DE ARMAZÓN (8 registros)
-- =============================================================================
INSERT INTO "appDatos_caracteristicaarmazon" (id, descripcion) VALUES
(1, 'Bisagras flexibles de acero inoxidable con resorte reforzado'),
(2, 'Puente nasal ergonómico con plaquetas de silicona antideslizante'),
(3, 'Estructura ultraliviana de menos de 18 gramos para uso prolongado'),
(4, 'Protección lateral integrada contra partículas y salpicaduras'),
(5, 'Material hipoalergénico libre de níquel apto para piel sensible'),
(6, 'Varillas con núcleo metálico ajustable y terminales antideslizantes'),
(7, 'Apto para cristales de alta graduación y lentes multifocales'),
(8, 'Sellado perimetral desmontable contra polvo en faenas mineras');

-- =============================================================================
-- 5. TRATAMIENTOS DE CRISTAL (6 registros)
-- =============================================================================
INSERT INTO "appDatos_tratamientocristal" (id, nombre_tratamiento, precio) VALUES
(1, 'Antirreflejo Premium', 18000),
(2, 'Filtro Luz Azul (Blue Cut)', 22000),
(3, 'Fotocromático Transitions Gen 8', 65000),
(4, 'Polarizado UV400', 38000),
(5, 'Endurecido Antirrayas Industrial', 15000),
(6, 'Antiempañante Hidrofóbico', 25000);

-- =============================================================================
-- 6. IMÁGENES DE CATÁLOGO (10 registros reutilizables)
-- =============================================================================
INSERT INTO "appDatos_imagencatalogo" (id, archivo) VALUES
(1, 'catalogo/optico_clasico_negro.jpg'),
(2, 'catalogo/optico_carey_acetato.jpg'),
(3, 'catalogo/optico_titanio_dorado.jpg'),
(4, 'catalogo/optico_transparente_tr90.jpg'),
(5, 'catalogo/sol_aviador_polarizado.jpg'),
(6, 'catalogo/sol_wayfarer_mate.jpg'),
(7, 'catalogo/sol_deportivo_envolvente.jpg'),
(8, 'catalogo/seguridad_mineria_sellado.jpg'),
(9, 'catalogo/seguridad_policarbonato_gris.jpg'),
(10, 'catalogo/seguridad_graduable_azul.jpg');

-- =============================================================================
-- 7. CATÁLOGO DE ARMAZONES (40 registros: 16 Ópticos, 12 De sol, 12 De seguridad)
-- =============================================================================
INSERT INTO "appDatos_catalogoarmazones" (
    id, marca, modelo, tipo_armazon, material, precio
) VALUES
-- Ópticos (1 - 16)
(1,  'Ray-Ban',       'RX5154 Clubmaster',       'Ópticos',      'Acetato y Metal',     129990),
(2,  'Ray-Ban',       'RX5228 Classic',          'Ópticos',      'Acetato',             119990),
(3,  'Oakley',        'OX8046 Airdrop',          'Ópticos',      'O-Matter',            134990),
(4,  'Oakley',        'OX5113 Lizard',           'Ópticos',      'Titanio',             179990),
(5,  'Vogue',         'VO5356 Cat-Eye',          'Ópticos',      'Acetato',              79990),
(6,  'Emporio Armani','EA3147 Rectangular',      'Ópticos',      'Acetato',             109990),
(7,  'Carrera',       'CA8852 Flex',             'Ópticos',      'Ultem',                94990),
(8,  'Polaroid',      'PLD D378 Eco',            'Ópticos',      'Bio-Acetato',          59990),
(9,  'Silhouette',    'TMA Must 5515',           'Ópticos',      'Titanio al Aire',     249990),
(10, 'Tommy Hilfiger','TH 1791 Slim',            'Ópticos',      'Acero Inoxidable',     99990),
(11, 'Lacoste',       'L2835 Urban',             'Ópticos',      'Acetato',              89990),
(12, 'Boss',          'BOSS 1106 Executive',     'Ópticos',      'Titanio y Acetato',   164990),
(13, 'Guess',         'GU2821 Elegance',         'Ópticos',      'Metal',                74990),
(14, 'Ralph',         'RA7115 Soft Square',      'Ópticos',      'Acetato',              84990),
(15, 'Krono',         'KR-104 Minimal',          'Ópticos',      'TR-90',                44990),
(16, 'Krono',         'KR-218 Nordic',           'Ópticos',      'TR-90',                49990),

-- De sol (17 - 28)
(17, 'Ray-Ban',       'RB3025 Aviator Large',    'De sol',       'Metal',               149990),
(18, 'Ray-Ban',       'RB2140 Original Wayfarer','De sol',       'Acetato',             144990),
(19, 'Oakley',        'OO9102 Holbrook',         'De sol',       'O-Matter',            159990),
(20, 'Oakley',        'OO9406 Sutro',            'De sol',       'O-Matter',            174990),
(21, 'Maui Jim',      'MJ407 Ho''okipa',         'De sol',       'Grilamid',            219990),
(22, 'Polaroid',      'PLD 2053/S Round',        'De sol',       'Acero Inoxidable',     64990),
(23, 'Carrera',       'Champion 65',             'De sol',       'Optyl',               119990),
(24, 'Persol',        'PO0649 Vintage',          'De sol',       'Acetato',             239990),
(25, 'Vogue',         'VO4173S Glam',            'De sol',       'Metal',                89990),
(26, 'Hawkers',       'One Polarized Dark',      'De sol',       'TR-90',                42990),
(27, 'Arnette',       'AN4202 Fastball',         'De sol',       'Nylon Inyectado',      79990),
(28, 'Costa Del Mar', 'Fantail Pro',             'De sol',       'Bio-Resina',          209990),

-- De seguridad (29 - 40)
(29, '3M',            'ZT200 Rx Safety',         'De seguridad', 'Policarbonato Reforzado', 69990),
(30, '3M',            'SecureFit SF400X',        'De seguridad', 'Policarbonato',           34990),
(31, 'MSA',           'Sierra Pro Graduable',    'De seguridad', 'Nylon Balístico',         74990),
(32, 'Uvex',          'Pheos CX2 Rx',            'De seguridad', 'Policarbonato y TPU',     62990),
(33, 'Uvex',          'Skyper SX2 Industrial',   'De seguridad', 'Nylon de Alto Impacto',   58990),
(34, 'Bollé Safety',  'Rush+ Seal Minería',      'De seguridad', 'Policarbonato y Espuma',  49990),
(35, 'Bollé Safety',  'Tryon OTG Rx',            'De seguridad', 'Policarbonato',           54990),
(36, 'Wiley X',       'WX Gravity Climate',      'De seguridad', 'Triloid Nylon',          139990),
(37, 'Wiley X',       'WX Valor Tactical',       'De seguridad', 'Triloid Nylon',          124990),
(38, 'Steelpro',      'Atacama Seal Z87',        'De seguridad', 'TR-90 Industrial',        45990),
(39, 'Steelpro',      'K2 Optico Faena',         'De seguridad', 'Policarbonato',           39990),
(40, 'Pentax Safety', 'F9800 Classic Rx',        'De seguridad', 'Propionato Celulosa',     67990);

-- Relaciones M2M de CatalogoArmazones: Colores
INSERT INTO "appDatos_catalogoarmazones_colores_armazon" (catalogoarmazones_id, colorarmazon_id) VALUES
(1,1),(1,2),(2,1),(2,2),(3,1),(3,3),(4,5),(4,1),(5,8),(5,2),
(6,1),(6,3),(7,1),(7,7),(8,2),(8,6),(9,4),(9,5),(10,3),(10,5),
(11,1),(11,7),(12,1),(12,4),(13,4),(13,8),(14,2),(14,6),(15,1),(15,6),
(16,3),(16,6),(17,4),(17,1),(18,1),(18,2),(19,1),(19,3),(20,1),(20,7),
(21,1),(21,2),(22,4),(22,5),(23,1),(23,8),(24,2),(24,1),(25,4),(25,8),
(26,1),(26,6),(27,1),(27,3),(28,1),(28,7),(29,1),(29,5),(30,1),(30,6),
(31,1),(31,3),(32,1),(32,7),(33,3),(33,1),(34,1),(34,6),(35,1),(35,5),
(36,1),(36,7),(37,1),(37,2),(38,1),(38,3),(39,1),(39,6),(40,2),(40,1);

-- Relaciones M2M de CatalogoArmazones: Certificaciones
INSERT INTO "appDatos_catalogoarmazones_certificaciones" (catalogoarmazones_id, certificacion_id) VALUES
(1,5),(2,5),(3,5),(4,5),(5,5),(6,5),(7,5),(8,5),(9,5),(10,5),
(11,5),(12,5),(13,5),(14,5),(15,5),(16,5),
(17,3),(17,4),(18,3),(18,4),(19,3),(19,4),(20,3),(20,4),(21,3),(21,4),
(22,3),(22,4),(23,3),(23,4),(24,3),(24,4),(25,3),(25,4),(26,3),(26,4),
(27,3),(27,4),(28,3),(28,4),
(29,1),(29,2),(29,5),(30,1),(30,2),(31,1),(31,6),(32,1),(32,2),(33,1),(33,2),
(34,1),(34,2),(34,3),(35,1),(35,2),(36,1),(36,3),(36,6),(37,1),(37,3),
(38,1),(38,5),(39,1),(39,2),(40,1),(40,6);

-- Relaciones M2M de CatalogoArmazones: Características
INSERT INTO "appDatos_catalogoarmazones_caracteristicas" (catalogoarmazones_id, caracteristicaarmazon_id) VALUES
(1,1),(1,7),(2,1),(2,6),(3,3),(3,6),(4,3),(4,5),(5,2),(5,5),
(6,1),(6,7),(7,3),(7,6),(8,5),(8,7),(9,3),(9,5),(10,2),(10,5),
(11,1),(11,6),(12,5),(12,7),(13,2),(13,3),(14,1),(14,7),(15,3),(15,5),
(16,3),(16,7),(17,2),(17,5),(18,1),(18,7),(19,3),(19,6),(20,3),(20,6),
(21,2),(21,3),(22,5),(22,3),(23,3),(23,7),(24,1),(24,6),(25,2),(25,5),
(26,3),(26,5),(27,6),(27,3),(28,2),(28,6),
(29,4),(29,7),(30,3),(30,4),(31,4),(31,8),(32,4),(32,7),(33,4),(33,6),
(34,4),(34,8),(35,4),(35,7),(36,4),(36,8),(37,4),(37,6),(38,4),(38,8),
(39,4),(39,3),(40,4),(40,7);

-- Relaciones M2M de CatalogoArmazones: Imágenes
INSERT INTO "appDatos_catalogoarmazones_imagenes" (catalogoarmazones_id, imagencatalogo_id) VALUES
(1,1),(2,2),(3,1),(4,3),(5,2),(6,1),(7,1),(8,2),(9,3),(10,3),
(11,1),(12,3),(13,3),(14,4),(15,4),(16,4),
(17,5),(18,6),(19,6),(20,7),(21,7),(22,5),(23,6),(24,6),(25,5),(26,6),(27,7),(28,7),
(29,10),(30,9),(31,8),(32,10),(33,10),(34,8),(35,9),(36,8),(37,8),(38,8),(39,9),(40,10);

-- =============================================================================
-- 8. DOCUMENTOS (Recetas, Firmas de Cotización/Entrega y Fotos de Postventa)
-- =============================================================================
INSERT INTO "appDatos_documento" (id, archivo, fecha_documento) VALUES
-- Recetas (1 - 6)
(1,  'documentos/receta_cliente1_ot1001.pdf',       '2026-08-10 10:15:00'),
(2,  'documentos/receta_cliente1_ot1002.pdf',       '2026-11-20 16:30:00'),
(3,  'documentos/receta_cliente2_ot1003.pdf',       '2026-09-05 11:00:00'),
(4,  'documentos/receta_cliente3_ot1005.pdf',       '2026-07-18 09:45:00'),
(5,  'documentos/receta_cliente3_ot1006.pdf',       '2026-12-01 15:20:00'),
(6,  'documentos/receta_cliente4_ot1007.pdf',       '2026-06-12 12:10:00'),
-- Firmas de Cotizaciones (7 - 12, únicas por OneToOneField)
(7,  'documentos/firma_cotizacion_1.png',           '2026-08-11 09:30:00'),
(8,  'documentos/firma_cotizacion_3.png',           '2026-09-06 14:15:00'),
(9,  'documentos/firma_cotizacion_4.png',           '2026-11-28 17:40:00'),
(10, 'documentos/firma_cotizacion_5.png',           '2026-07-19 10:05:00'),
(11, 'documentos/firma_cotizacion_6.png',           '2026-12-02 11:50:00'),
(12, 'documentos/firma_cotizacion_7.png',           '2026-06-13 16:00:00'),
-- Firmas de Entregas (13 - 17, únicas por OneToOneField)
(13, 'documentos/firma_entrega_ot1001.png',         '2026-08-22 18:10:00'),
(14, 'documentos/firma_entrega_ot1003.png',         '2026-09-18 12:30:00'),
(15, 'documentos/firma_entrega_ot1005.png',         '2026-08-01 17:00:00'),
(16, 'documentos/firma_entrega_ot1007.png',         '2026-06-25 11:45:00'),
(17, 'documentos/firma_entrega_opv5004.png',        '2026-09-29 15:20:00'),
-- Evidencias fotográficas de Postventa y Evaluaciones (18 - 23)
(18, 'documentos/postventa_5001_bisagra.jpg',       '2026-12-10 10:00:00'),
(19, 'documentos/postventa_5002_antirreflejo.jpg',  '2026-11-15 11:30:00'),
(20, 'documentos/postventa_5003_cristal_roto.jpg',  '2026-11-25 09:20:00'),
(21, 'documentos/postventa_5004_sellado_faena.jpg', '2026-09-10 14:00:00'),
(22, 'documentos/evaluacion_5002_microscopio.jpg',  '2026-11-22 16:10:00'),
(23, 'documentos/evaluacion_5003_impacto.jpg',      '2026-12-02 13:45:00');

-- =============================================================================
-- 9. HORAS DE ATENCIÓN VISUAL (4 registros, 1 por cliente)
-- =============================================================================
INSERT INTO "appDatos_horaatencionvisual" (id, cliente_id, proposito_receta, fecha) VALUES
(1, 1, 'Control anual de miopía y astigmatismo para trabajo en oficina', '2026-08-09 10:00:00'),
(2, 2, 'Evaluación para lentes de seguridad graduados de faena minera',  '2026-09-04 15:30:00'),
(3, 3, 'Adaptación de receta multifocal para lectura y conducción',      '2026-07-17 11:15:00'),
(4, 4, 'Revisión de agudeza visual y fatiga ocular por pantallas',       '2026-06-11 16:45:00');

-- =============================================================================
-- 10. COTIZACIONES (8 registros variados, 2 por cada uno de los 4 clientes)
-- =============================================================================
INSERT INTO "appDatos_cotizacion" (
    id, cliente_id, convenio_solicitado_id, monto_cubierto_convenio,
    aceptada_por_cliente, firma_id, estado, observaciones,
    fecha_envio, fecha_respuesta, estado_convenio, motivo_rechazo_convenio,
    fecha_resolucion_convenio, convenio_resuelto_por_id, pago_aceptado
) VALUES
-- Cliente 1
(1, 1, 1, 55000, TRUE,  7,    'aceptada',  'Descuento Codelco aplicado sobre lente completo.',
    '2026-08-10 12:00:00', '2026-08-11 09:30:00', 'aprobado',  '', '2026-08-10 16:00:00', NULL, TRUE),
(2, 1, 1, 30000, FALSE, NULL, 'enviada',   'Esperando confirmación del cliente para lentes de sol graduados.',
    '2026-11-21 10:00:00', NULL,                  'pendiente', '', NULL,                  NULL, FALSE),

-- Cliente 2
(3, 2, 3, 72000, TRUE,  8,    'aceptada',  'Lentes de seguridad graduados con cobertura Mutual.',
    '2026-09-05 14:00:00', '2026-09-06 14:15:00', 'aprobado',  '', '2026-09-06 09:00:00', NULL, TRUE),
(4, 2, NULL, 0,  TRUE,  9,    'aceptada',  'Compra particular sin convenio, lentes de sol sin receta.',
    '2026-11-27 11:00:00', '2026-11-28 17:40:00', '',          '', NULL,                  NULL, TRUE),

-- Cliente 3
(5, 3, 2, 48000, TRUE,  10,   'aceptada',  'Multifocales con beneficio Caja Los Andes.',
    '2026-07-18 15:00:00', '2026-07-19 10:05:00', 'aprobado',  '', '2026-07-19 08:30:00', NULL, TRUE),
(6, 3, 4, 40000, TRUE,  11,   'aceptada',  'Convenio BancoEstado rechazado por tope anual; cliente acepta pagar total.',
    '2026-12-01 17:00:00', '2026-12-02 11:50:00', 'rechazado', 'El afiliado ya utilizó su cupo anual de beneficio óptico.', '2026-12-02 09:15:00', NULL, FALSE),

-- Cliente 4
(7, 4, 5, 65000, TRUE,  12,   'aceptada',  'Lentes de seguridad para terreno aprobados por ACHS.',
    '2026-06-12 15:30:00', '2026-06-13 16:00:00', 'aprobado',  '', '2026-06-13 10:00:00', NULL, TRUE),
(8, 4, NULL, 0,  FALSE, NULL, 'borrador',  'Borrador interno para segundo par de descanso en oficina.',
    NULL,                  NULL,                  '',          '', NULL,                  NULL, FALSE);

-- =============================================================================
-- 11. ENTREGAS (5 registros: 4 para Órdenes de Trabajo retiradas + 1 para Postventa)
-- =============================================================================
INSERT INTO "appDatos_entrega" (
    id, cliente_id, rut_receptor, nombre_receptor, receptor_es_titular,
    firma_id, fecha_de_entrega, prueba_vision, observaciones
) VALUES
(1, 1, '16.452.819-3', 'Camila Rojas Herrera',       TRUE,  13, '2026-08-22', TRUE,  'Ajuste de varillas realizado en tienda; visión nítida.'),
(2, 2, '14.983.204-K', 'Rodrigo Morales Vega',       TRUE,  14, '2026-09-18', TRUE,  'Se entrega con estuche rígido y certificado ANSI Z87.1.'),
(3, 3, '12.345.678-5', 'Patricia Muñoz Soto',        FALSE, 15, '2026-08-01', FALSE, 'Retira cónyuge con poder simple y cédula vigente.'),
(4, 4, '18.721.093-2', 'Felipe Araya Contreras',     TRUE,  16, '2026-06-25', TRUE,  'Prueba de calce con sellado antipolvo conforme.'),
(5, 4, '18.721.093-2', 'Felipe Araya Contreras',     TRUE,  17, '2026-09-29', TRUE,  'Entrega de postventa con sellado reemplazado sin costo.');

-- =============================================================================
-- 12. ÓRDENES DE TRABAJO (8 registros: 2 por cliente, estados y tipos variados)
-- =============================================================================
INSERT INTO "appDatos_ordentrabajo" (
    id, numero_orden, fecha_ingreso, cliente_id, armazon_id, receta_id,
    receta_externa, proposito_lentes, tipo_cristal, precio_cristal,
    informacion_pago_id, vendedor_id, estado, laboratorio, cantidad, entrega_id
) VALUES
-- Cliente 1 (OT 1001 entregada + OT 1002 en etapa inicial)
(1, 1001, '2026-08-10 10:30:00', 1, 1,  1, FALSE, 'Uso permanente oficina y conducción', 'Monofocales',  65000, 1, NULL, 'Lentes retirados',     'Lab Óptico Norte',       1, 1),
(2, 1002, '2026-11-20 16:45:00', 1, 17, 2, TRUE,  'Conducción diurna con sol intenso',   'Monofocales',  85000, 2, NULL, 'Solicitud recibida',   NULL,                     1, NULL),

-- Cliente 2 (OT 1003 entregada + OT 1004 lista para retiro)
(3, 1003, '2026-09-05 11:20:00', 2, 29, 3, FALSE, 'Operación en planta minera',          'Bifocales',    95000, 3, NULL, 'Lentes retirados',     'Essilor Industrial',     1, 2),
(4, 1004, '2026-11-27 10:15:00', 2, 19, NULL, FALSE, 'Uso recreativo y alta radiación UV','Sin Receta',   35000, 4, NULL, 'Listo para retiro',    'Taller Central Calama',  1, NULL),

-- Cliente 3 (OT 1005 entregada + OT 1006 presupuesto aceptado pendiente de pago)
(5, 1005, '2026-07-18 10:00:00', 3, 9,  4, TRUE,  'Lectura, computador y manejo',        'Multifocales', 185000, 5, NULL, 'Lentes retirados',    'Zeiss Lab Santiago',     1, 3),
(6, 1006, '2026-12-01 15:40:00', 3, 12, 5, FALSE, 'Lectura de documentos y pantallas',   'Monofocales',  70000, 6, NULL, 'Presupuesto aceptado', 'Lab Óptico Norte',       2, NULL),

-- Cliente 4 (OT 1007 entregada + OT 1008 en montaje)
(7, 1007, '2026-06-12 12:30:00', 4, 34, 6, FALSE, 'Faena en terreno con polvo',          'Monofocales',  78000, 7, NULL, 'Lentes retirados',     'Essilor Industrial',     1, 4),
(8, 1008, '2026-12-05 09:50:00', 4, 4,  6, FALSE, 'Descanso visual frente a monitores',  'Monofocales',  60000, 8, NULL, 'En montaje',           'Taller Central Calama',  1, NULL);

-- Relaciones M2M de OrdenTrabajo: Tratamientos de cristal
INSERT INTO "appDatos_ordentrabajo_tratamientos_cristal" (ordentrabajo_id, tratamientocristal_id) VALUES
(1, 1), (1, 2),
(2, 4),
(3, 5), (3, 6),
(4, 4),
(5, 1), (5, 3),
(6, 2),
(7, 5), (7, 6),
(8, 1), (8, 2);

-- =============================================================================
-- 13. ÓRDENES DE POSTVENTA (4 registros: 1 por cliente, en etapas distintas)
-- =============================================================================
INSERT INTO "appDatos_ordenpostventa" (
    id, numero_orden, cliente_id, producto_id, motivo, descripcion_desperfecto,
    observaciones, fecha_recepcion_garantia, fecha_lista_retiro,
    fecha_recepcion_laboratorio, fecha_envio_laboratorio,
    accion_realizada, laboratorio, entrega_id
) VALUES
-- Cliente 1: Recién ingresada en garantía, pendiente de envío y evaluación
(1, 5001, 1, 1,
    'Holgura excesiva en bisagra derecha',
    'La varilla derecha perdió tensión sin golpes visibles y se cae al inclinar la cabeza.',
    'Cliente solicita revisión por garantía de fábrica dentro de los 6 meses.',
    '2026-12-10', NULL, NULL, NULL,
    '', NULL, NULL),

-- Cliente 2: En laboratorio tras evaluación favorable de garantía
(2, 5002, 2, 3,
    'Desprendimiento de capa antirreflejo',
    'Aparición de manchas tipo telaraña en el borde superior del cristal izquierdo.',
    'Uso diario en turno 7x7, limpieza realizada solo con líquido óptico.',
    '2026-11-15', NULL, '2026-11-19', '2026-11-17',
    'Reposición de cristal izquierdo en proceso', 'Essilor Industrial', NULL),

-- Cliente 3: Evaluada como mal uso, lista para retiro en óptica (sin entregar aún)
(3, 5003, 3, 5,
    'Fractura en borde del cristal multifocal',
    'Astilla en el margen inferior del lente derecho tras caída accidental en pavimento.',
    'Se informó presupuesto de reemplazo con descuento por cliente frecuente.',
    '2026-11-25', '2026-12-08 16:30:00', '2026-11-28', '2026-11-26',
    'Pulido preventivo y presupuesto de reposición', 'Zeiss Lab Santiago', NULL),

-- Cliente 4: Garantía aprobada, reparada y ya entregada al cliente
(4, 5004, 4, 7,
    'Despegue de espuma de sellado perimetral',
    'El inserto de espuma antipolvo se soltó de la montura a menos de 3 meses de uso.',
    'Reemplazo cubierto 100% por garantía del fabricante.',
    '2026-09-10', '2026-09-25 11:00:00', '2026-09-14', '2026-09-11',
    'Cambio completo de marco y sellado perimetral', 'Essilor Industrial', 5);

-- Relaciones M2M de OrdenPostventa: Imágenes del producto
INSERT INTO "appDatos_ordenpostventa_imagenes_producto" (ordenpostventa_id, documento_id) VALUES
(1, 18),
(2, 19),
(3, 20),
(4, 21);

-- =============================================================================
-- 14. EVALUACIONES DE POSTVENTA (3 registros: OPV 5002, 5003 y 5004)
-- =============================================================================
INSERT INTO "appDatos_evaluacionpostventa" (
    id, orden_postventa_id, descripcion_falla, evaluacion_taller,
    aplica_garantia, aplica_mal_uso, resultado_evaluacion, fecha, evaluado_por_id
) VALUES
(1, 2,
    'Crazing / delaminación prematura del tratamiento superficial en ojo izquierdo.',
    'Inspección bajo lupa confirma defecto de adherencia de fábrica sin rayas mecánicas.',
    TRUE, FALSE,
    'Garantía aprobada. Se ordena fabricación de cristal nuevo sin costo para el cliente.',
    '2026-11-22 16:15:00', NULL),

(2, 3,
    'Fractura concoidal en borde inferior del cristal multifocal derecho.',
    'Se observan marcas de impacto directo contra superficie dura y deformación leve del taladro.',
    FALSE, TRUE,
    'No aplica garantía por daño accidental. Se ofrece reposición con 20% de descuento comercial.',
    '2026-12-02 14:00:00', NULL),

(3, 4,
    'Falla del adhesivo estructural en el sello de espuma perimetral.',
    'Defecto de lote confirmado por proveedor en serie Bollé Rush+.',
    TRUE, FALSE,
    'Garantía aprobada. Se reemplaza armazón completo y se traspasan cristales originales.',
    '2026-09-16 12:30:00', NULL);

-- Relaciones M2M de EvaluacionPostventa: Imágenes de respaldo
INSERT INTO "appDatos_evaluacionpostventa_imagenes_producto" (evaluacionpostventa_id, documento_id) VALUES
(1, 22),
(2, 23),
(3, 21);

-- =============================================================================
-- 3. SINCRONIZAR SECUENCIAS EN POSTGRESQL
-- =============================================================================

SELECT setval(pg_get_serial_sequence('"appDatos_convenio"', 'id'), (SELECT MAX(id) FROM "appDatos_convenio"));
SELECT setval(pg_get_serial_sequence('"appDatos_certificacion"', 'id'), (SELECT MAX(id) FROM "appDatos_certificacion"));
SELECT setval(pg_get_serial_sequence('"appDatos_colorarmazon"', 'id'), (SELECT MAX(id) FROM "appDatos_colorarmazon"));
SELECT setval(pg_get_serial_sequence('"appDatos_caracteristicaarmazon"', 'id'), (SELECT MAX(id) FROM "appDatos_caracteristicaarmazon"));
SELECT setval(pg_get_serial_sequence('"appDatos_tratamientocristal"', 'id'), (SELECT MAX(id) FROM "appDatos_tratamientocristal"));
SELECT setval(pg_get_serial_sequence('"appDatos_imagencatalogo"', 'id'), (SELECT MAX(id) FROM "appDatos_imagencatalogo"));
SELECT setval(pg_get_serial_sequence('"appDatos_catalogoarmazones"', 'id'), (SELECT MAX(id) FROM "appDatos_catalogoarmazones"));
SELECT setval(pg_get_serial_sequence('"appDatos_documento"', 'id'), (SELECT MAX(id) FROM "appDatos_documento"));
SELECT setval(pg_get_serial_sequence('"appDatos_horaatencionvisual"', 'id'), (SELECT MAX(id) FROM "appDatos_horaatencionvisual"));
SELECT setval(pg_get_serial_sequence('"appDatos_cotizacion"', 'id'), (SELECT MAX(id) FROM "appDatos_cotizacion"));
SELECT setval(pg_get_serial_sequence('"appDatos_entrega"', 'id'), (SELECT MAX(id) FROM "appDatos_entrega"));
SELECT setval(pg_get_serial_sequence('"appDatos_ordentrabajo"', 'id'), (SELECT MAX(id) FROM "appDatos_ordentrabajo"));
SELECT setval(pg_get_serial_sequence('"appDatos_ordenpostventa"', 'id'), (SELECT MAX(id) FROM "appDatos_ordenpostventa"));
SELECT setval(pg_get_serial_sequence('"appDatos_evaluacionpostventa"', 'id'), (SELECT MAX(id) FROM "appDatos_evaluacionpostventa"));

COMMIT;