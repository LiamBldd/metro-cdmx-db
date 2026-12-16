DROP TABLE IF EXISTS reservar, conducir, telefono, hangar, conectar,
    acceso, pertenecer, tren, conductor, servicio, estacion, linea CASCADE;


-- ---------------------------------------------------------------------
-- Nivel 1: tablas que no dependen de ninguna otra
-- ---------------------------------------------------------------------

CREATE TABLE linea (
    numero_linea  int           PRIMARY KEY CHECK (numero_linea > 0),
    nombre        varchar(100)  NOT NULL UNIQUE
);

CREATE TABLE estacion (
    numero_estacion  int           PRIMARY KEY CHECK (numero_estacion > 0),
    jefe_estacion    varchar(150)  NOT NULL,
    nombre_estacion  varchar(100)  NOT NULL,
    hora_apertura    time          NOT NULL DEFAULT '05:00',
    hora_cierre      time          NOT NULL DEFAULT '24:00',
    -- En el diagrama aparece como Time: se corrige a texto de 10 dígitos.
    telefono         char(10)      NOT NULL CHECK (telefono ~ '^[0-9]{10}$'),
    CHECK (hora_cierre > hora_apertura)
);

CREATE TABLE servicio (
    id_servicio  int           PRIMARY KEY CHECK (id_servicio > 0),
    nombre       varchar(100)  NOT NULL,
    tipo         varchar(100)  NOT NULL
);

CREATE TABLE conductor (
    curp        char(18)       PRIMARY KEY CHECK (char_length(curp) = 18),
    nombre      varchar(100)   NOT NULL,
    paterno     varchar(100)   NOT NULL,
    materno     varchar(100),               -- puede no tener segundo apellido
    sexo        char(1)        NOT NULL CHECK (sexo IN ('H', 'M')),
    salario     numeric(10,2)  NOT NULL CHECK (salario > 0),
    nacimiento  date           NOT NULL CHECK (nacimiento >= '1940-01-01'),
    estado      varchar(100)   NOT NULL
);


-- ---------------------------------------------------------------------
-- Nivel 2: dependen de las tablas del nivel 1
-- ---------------------------------------------------------------------

CREATE TABLE tren (
    id_tren       int           PRIMARY KEY CHECK (id_tren > 0),
    -- Puede ser NULL solo mientras el tren está en reparación (ver CHECK abajo).
    numero_linea  int           REFERENCES linea(numero_linea),
    marca         varchar(100)  NOT NULL,
    estatus       boolean       NOT NULL DEFAULT TRUE,   -- TRUE = en servicio
    vagones       int           NOT NULL CHECK (vagones > 0),
    anio_fabrica  int           NOT NULL CHECK (anio_fabrica BETWEEN 1969 AND 2030),
    CHECK (numero_linea IS NOT NULL OR estatus = FALSE)
);

CREATE TABLE pertenecer (
    numero_linea     int  NOT NULL REFERENCES linea(numero_linea),
    numero_estacion  int  NOT NULL REFERENCES estacion(numero_estacion),
    orden            int  NOT NULL CHECK (orden > 0),  -- posición en la línea
    PRIMARY KEY (numero_linea, numero_estacion),
    UNIQUE (numero_linea, orden)       -- dos estaciones no ocupan la misma posición
);

CREATE TABLE acceso (
    numero_estacion  int   NOT NULL REFERENCES estacion(numero_estacion),
    numero_acceso    int   NOT NULL CHECK (numero_acceso > 0),
    hora_apertura    time  NOT NULL DEFAULT '05:00',
    hora_cierre      time  NOT NULL DEFAULT '24:00',
    PRIMARY KEY (numero_estacion, numero_acceso),
    CHECK (hora_cierre > hora_apertura)
);

CREATE TABLE conectar (
    numero_estacion  int  NOT NULL REFERENCES estacion(numero_estacion),
    id_servicio      int  NOT NULL REFERENCES servicio(id_servicio),
    PRIMARY KEY (numero_estacion, id_servicio)
);

CREATE TABLE hangar (
    id_hangar        int  PRIMARY KEY CHECK (id_hangar > 0),
    numero_estacion  int  NOT NULL REFERENCES estacion(numero_estacion)
);

CREATE TABLE telefono (
    curp      char(18)  NOT NULL REFERENCES conductor(curp),
    telefono  char(10)  NOT NULL CHECK (telefono ~ '^[0-9]{10}$'),
    PRIMARY KEY (curp, telefono)
);


-- ---------------------------------------------------------------------
-- Nivel 3: dependen de tablas del nivel 2
-- ---------------------------------------------------------------------

CREATE TABLE conducir (
    id_tren      int       NOT NULL REFERENCES tren(id_tren),
    curp         char(18)  NOT NULL REFERENCES conductor(curp),
    fecha        date      NOT NULL,
    hora_inicio  time      NOT NULL,
    hora_fin     time      NOT NULL,
    -- M = matutino, V = vespertino, N = nocturno
    turno        char(1)   NOT NULL CHECK (turno IN ('M', 'V', 'N')),
    PRIMARY KEY (id_tren, curp, fecha),
    UNIQUE (curp, fecha)   -- un conductor no maneja dos trenes el mismo día
);

CREATE TABLE reservar (
    id_tren       int   NOT NULL REFERENCES tren(id_tren),
    id_hangar     int   NOT NULL REFERENCES hangar(id_hangar),
    fecha_inicio  date  NOT NULL,
    fecha_fin     date,               -- NULL = el tren sigue en el hangar
    PRIMARY KEY (id_tren, id_hangar, fecha_inicio),
    CHECK (fecha_fin IS NULL OR fecha_fin >= fecha_inicio)
);