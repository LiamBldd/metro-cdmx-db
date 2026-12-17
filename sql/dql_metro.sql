-- a. Mostrar el número de estaciones que se tienen por línea.
SELECT numero_linea, COUNT(*) AS num_estaciones
FROM pertenecer
GROUP BY numero_linea
ORDER BY numero_linea;

-- b. Información de los conductores que condujeron en el horario de las
--    06:00 a las 13:00 horas durante el tercer trimestre de 2025.
SELECT DISTINCT k.*
FROM conductor k
JOIN conducir c ON c.curp = k.curp
WHERE c.hora_inicio >= '06:00'
  AND c.hora_fin    <= '13:00'
  AND c.fecha BETWEEN '2025-07-01' AND '2025-09-30'
ORDER BY k.paterno, k.materno, k.nombre;

-- c. Información de los trenes que entraron en reparación el día
--    07 de diciembre de 2025, indicando el hangar al que fueron enviados.
SELECT t.*,
       r.id_hangar,
       e.nombre_estacion AS estacion_hangar,
       r.fecha_inicio,
       r.fecha_fin
FROM tren t
JOIN reservar r ON r.id_tren = t.id_tren
JOIN hangar h   ON h.id_hangar = r.id_hangar
JOIN estacion e ON e.numero_estacion = h.numero_estacion
WHERE r.fecha_inicio = '2025-12-07'
ORDER BY t.id_tren;

-- d. Información de los conductores que son mayores de 35 y menores de
--    60 años, que conducen trenes en líneas con número par.
SELECT DISTINCT k.*, t.numero_linea
FROM conductor k
JOIN conducir c ON c.curp = k.curp
JOIN tren t     ON t.id_tren = c.id_tren
WHERE date_part('year', age(k.nacimiento)) > 35
  AND date_part('year', age(k.nacimiento)) < 60
  AND t.numero_linea % 2 = 0
ORDER BY k.paterno, k.materno, k.nombre;


-- e. Información de las estaciones que tienen accesos con horario
--    diferente en que opera la estación correspondiente.
SELECT DISTINCT e.*
FROM estacion e
JOIN acceso a ON a.numero_estacion = e.numero_estacion
WHERE a.hora_apertura <> e.hora_apertura
   OR a.hora_cierre   <> e.hora_cierre;


-- f. Información de las conductoras que ganan entre $12,000.00 y
--    $15,500.00 y que no están conduciendo, porque su tren se mandó a reparar.
SELECT DISTINCT k.*, t.id_tren
FROM conductor k
JOIN conducir c ON c.curp = k.curp
JOIN tren t     ON t.id_tren = c.id_tren
WHERE k.sexo = 'M'
  AND k.salario BETWEEN 12000 AND 15500
  AND t.estatus = FALSE
ORDER BY k.paterno, k.materno, k.nombre;


-- g. Indicar el número de días que los trenes de las líneas impares
--    estuvieron en reparación durante el primer semestre de 2025.
SELECT t.id_tren,
       t.numero_linea,
       SUM( LEAST(COALESCE(r.fecha_fin, DATE '2025-06-30'), DATE '2025-06-30')
          - GREATEST(r.fecha_inicio, DATE '2025-01-01')
          + 1 ) AS dias_reparacion
FROM tren t
JOIN reservar r ON r.id_tren = t.id_tren
WHERE t.numero_linea % 2 = 1
  AND r.fecha_inicio <= '2025-06-30'
  AND (r.fecha_fin IS NULL OR r.fecha_fin >= '2025-01-01')
GROUP BY t.id_tren, t.numero_linea
ORDER BY t.numero_linea, t.id_tren;


-- h. Información de los conductores que no están asignados a ningún tren,
--    cuyo primer apellido sea ALONSO.
-- Con NOT IN
SELECT * FROM conductor
WHERE paterno = 'ALONSO'
  AND curp NOT IN (SELECT curp FROM conducir);

-- Con LEFT JOIN
SELECT k.* FROM conductor k
LEFT JOIN conducir c ON c.curp = k.curp
WHERE k.paterno = 'ALONSO' AND c.curp IS NULL;

-- i. Información de las estaciones que tienen conexión a otro servicio de
--    transporte, indicando los servicios a los que se conecta.
SELECT e.numero_estacion,
       e.nombre_estacion,
       s.nombre AS servicio,
       s.tipo
FROM estacion e
JOIN conectar c ON c.numero_estacion = e.numero_estacion
JOIN servicio s ON s.id_servicio = c.id_servicio
ORDER BY e.numero_estacion, s.tipo;


-- j. Mostrar para los trenes de la marca Bombardier, el detalle de las
--    reservaciones que hicieron durante los trimestres impares de 2024.
WHERE t.marca = 'Bombardier'
  AND (r.fecha_inicio BETWEEN '2024-01-01' AND '2024-03-31'
    OR r.fecha_inicio BETWEEN '2024-07-01' AND '2024-09-30')

-- k. Mostrar la información de las conductoras de entre 35 y 45 años,
--    que laboran exclusivamente en horario VESPERTINO.
    SELECT k.curp, k.nombre, k.paterno, k.materno
FROM conductor k
JOIN conducir c ON c.curp = k.curp
WHERE k.sexo = 'M'
  AND date_part('year', age(k.nacimiento)) BETWEEN 35 AND 45
GROUP BY k.curp, k.nombre, k.paterno, k.materno
HAVING bool_and(c.turno = 'V');

-- l. Mostrar el total de trenes por línea, marca y estatus.
SELECT numero_linea,
       marca,
       estatus,
       COUNT(*) AS total_trenes
FROM tren
GROUP BY numero_linea, marca, estatus
ORDER BY numero_linea, marca, estatus;

-- m. Información de las reservaciones y trenes que se tienen por hangar,
--    para las estaciones pares.
SELECT h.id_hangar,
       h.numero_estacion,
       e.nombre_estacion,
       COUNT(r.id_tren)          AS num_reservaciones,
       COUNT(DISTINCT r.id_tren) AS num_trenes
FROM hangar h
JOIN estacion e     ON e.numero_estacion = h.numero_estacion
LEFT JOIN reservar r ON r.id_hangar = h.id_hangar
WHERE h.numero_estacion % 2 = 0
GROUP BY h.id_hangar, h.numero_estacion, e.nombre_estacion
ORDER BY h.numero_estacion, h.id_hangar;

-- n. Información de las estaciones que no tienen ningún hangar asociado.
-- Con NOT IN
SELECT * FROM estacion
WHERE numero_estacion NOT IN (SELECT numero_estacion FROM hangar);

-- Con LEFT JOIN
SELECT e.* FROM estacion e
LEFT JOIN hangar h ON h.numero_estacion = e.numero_estacion
WHERE h.id_hangar IS NULL;

-- o. Número de conductores mayores de 38 años, por estado de procedencia y sexo.
SELECT estado,
       sexo,
       COUNT(*) AS num_conductores
FROM conductor
WHERE date_part('year', age(nacimiento)) > 38
GROUP BY estado, sexo
ORDER BY estado, sexo;

-- p. Información de los conductores de 25 a 45 años que conduzcan trenes
--    de la marca CAF y que tengan asignados turnos MATUTINO, NOCTURNO o ambos.
SELECT DISTINCT k.*
FROM conductor k
JOIN conducir c ON c.curp = k.curp
JOIN tren t     ON t.id_tren = c.id_tren
WHERE t.marca = 'CAF'
  AND date_part('year', age(k.nacimiento)) BETWEEN 25 AND 45
  AND c.turno IN ('M', 'N')
ORDER BY k.paterno, k.materno, k.nombre;


-- q. Información de los conductores que tengan la cadena SIMÓN en cualquier
--    posición y que ganen menos que el salario promedio.
SELECT k.*
FROM conductor k
WHERE (k.nombre || ' ' || k.paterno || ' ' || COALESCE(k.materno, '')) LIKE '%SIMÓN%'
  AND k.salario < (SELECT AVG(salario) FROM conductor)
ORDER BY k.salario;

-- r. Trenes que tengan 10 vagones que sean de la marca Alstom.
SELECT *
FROM tren
WHERE vagones = 10
  AND marca = 'Alstom'
ORDER BY id_tren;

-- s. Información de los conductores que manejen trenes con año de
--    fabricación posterior al 2020.
SELECT DISTINCT k.*
FROM conductor k
JOIN conducir c ON c.curp = k.curp
JOIN tren t     ON t.id_tren = c.id_tren
WHERE t.anio_fabrica > 2020
ORDER BY k.paterno, k.materno, k.nombre;

-- t. Obtener una lista de los conductores cuyo apellido paterno comience
--    con las letras A, D, G, J, L, P o R.
SELECT curp, nombre, paterno, materno
FROM conductor
WHERE paterno LIKE 'A%'
   OR paterno LIKE 'D%'
   OR paterno LIKE 'G%'
   OR paterno LIKE 'J%'
   OR paterno LIKE 'L%'
   OR paterno LIKE 'P%'
   OR paterno LIKE 'R%'
ORDER BY paterno, materno, nombre;

-- u. Obtener la información de los trenes que al día 31 de octubre de 2025
--    no hayan salido de reparación.
SELECT t.*,
       r.id_hangar,
       r.fecha_inicio,
       r.fecha_fin
FROM tren t
JOIN reservar r ON r.id_tren = t.id_tren
WHERE r.fecha_inicio <= '2025-10-31'
  AND (r.fecha_fin IS NULL OR r.fecha_fin > '2025-10-31')
ORDER BY t.id_tren;

-- v. Un reporte que indique el número de reparaciones que han tenido
--    los trenes, por marca.
SELECT t.marca,
       COUNT(r.id_tren)          AS num_reparaciones,
       COUNT(DISTINCT r.id_tren) AS trenes_reparados
FROM tren t
LEFT JOIN reservar r ON r.id_tren = t.id_tren
GROUP BY t.marca
ORDER BY num_reparaciones DESC;

-- w. Incrementar en un 15% el salario de los conductores que tengan
--    entre 35 y 45 años.
UPDATE conductor
SET salario = salario * 1.15
WHERE date_part('year', age(nacimiento)) BETWEEN 35 AND 45;

-- x. Borrar toda la información de los trenes de la marca BOMBARDIER que
--    tengan más de 35 años de servicio.
DELETE FROM tren
WHERE marca = 'Bombardier'
  AND extract(year FROM current_date) - anio_fabrica > 35;

  -- y. Insertar una flota de 20 trenes de la marca CAF que fueron construidos
--    en 2025 y que serán distribuidos de manera equitativa en las líneas 1 y 3.
INSERT INTO tren (id_tren, numero_linea, marca, estatus, vagones, anio_fabrica)
SELECT (SELECT MAX(id_tren) FROM tren) + n,
       CASE WHEN n <= 10 THEN 1 ELSE 3 END,
       'CAF',
       TRUE,
       9,
       2025
FROM generate_series(1, 20) AS n;
