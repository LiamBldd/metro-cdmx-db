import random
import unicodedata
from datetime import date, timedelta
from pathlib import Path

random.seed(2027)

OUTPUT = Path(__file__).resolve().parent.parent / "sql" / "dml_metro.sql"

# Fecha de referencia para calcular edades (semana de entrega del proyecto).
TODAY = date(2026, 12, 17)

# ---------------------------------------------------------------------------
# 1. Datos reales: líneas y estaciones en orden
#    Las líneas A y B se guardan con número 10 y 11.
# ---------------------------------------------------------------------------

LINES = {
    1: ("Línea 1", [
        "Observatorio", "Tacubaya", "Juanacatlán", "Chapultepec", "Sevilla",
        "Insurgentes", "Cuauhtémoc", "Balderas", "Salto del Agua",
        "Isabel la Católica", "Pino Suárez", "Merced", "Candelaria",
        "San Lázaro", "Moctezuma", "Balbuena", "Boulevard Puerto Aéreo",
        "Gómez Farías", "Zaragoza", "Pantitlán"]),
    2: ("Línea 2", [
        "Cuatro Caminos", "Panteones", "Tacuba", "Cuitláhuac", "Popotla",
        "Colegio Militar", "Normal", "San Cosme", "Revolución", "Hidalgo",
        "Bellas Artes", "Allende", "Zócalo/Tenochtitlan", "Pino Suárez",
        "San Antonio Abad", "Chabacano", "Viaducto", "Xola",
        "Villa de Cortés", "Nativitas", "Portales", "Ermita",
        "General Anaya", "Tasqueña"]),
    3: ("Línea 3", [
        "Indios Verdes", "Deportivo 18 de Marzo", "Potrero", "La Raza",
        "Tlatelolco", "Guerrero", "Hidalgo", "Juárez", "Balderas",
        "Niños Héroes", "Hospital General", "Centro Médico",
        "Etiopía/Plaza de la Transparencia", "Eugenia", "División del Norte",
        "Zapata", "Coyoacán", "Viveros/Derechos Humanos",
        "Miguel Ángel de Quevedo", "Copilco", "Universidad"]),
    4: ("Línea 4", [
        "Martín Carrera", "Talismán", "Bondojito", "Consulado",
        "Canal del Norte", "Morelos", "Candelaria", "Fray Servando",
        "Jamaica", "Santa Anita"]),
    5: ("Línea 5", [
        "Politécnico", "Instituto del Petróleo", "Autobuses del Norte",
        "La Raza", "Misterios", "Valle Gómez", "Consulado", "Eduardo Molina",
        "Aragón", "Oceanía", "Terminal Aérea", "Hangares", "Pantitlán"]),
    6: ("Línea 6", [
        "El Rosario", "Tezozómoc", "Azcapotzalco",
        "Ferrería/Arena Ciudad de México", "Norte 45", "Vallejo",
        "Instituto del Petróleo", "Lindavista", "Deportivo 18 de Marzo",
        "La Villa-Basílica", "Martín Carrera"]),
    7: ("Línea 7", [
        "El Rosario", "Aquiles Serdán", "Camarones", "Refinería", "Tacuba",
        "San Joaquín", "Polanco", "Auditorio", "Constituyentes", "Tacubaya",
        "San Pedro de los Pinos", "San Antonio", "Mixcoac",
        "Barranca del Muerto"]),
    8: ("Línea 8", [
        "Garibaldi/Lagunilla", "Bellas Artes", "San Juan de Letrán",
        "Salto del Agua", "Doctores", "Obrera", "Chabacano", "La Viga",
        "Santa Anita", "Coyuya", "Iztacalco", "Apatlaco", "Aculco",
        "Escuadrón 201", "Atlalilco", "Iztapalapa", "Cerro de la Estrella",
        "UAM-I", "Constitución de 1917"]),
    9: ("Línea 9", [
        "Tacubaya", "Patriotismo", "Chilpancingo", "Centro Médico",
        "Lázaro Cárdenas", "Chabacano", "Jamaica", "Mixiuhca", "Velódromo",
        "Ciudad Deportiva", "Puebla", "Pantitlán"]),
    12: ("Línea 12", [
        "Mixcoac", "Insurgentes Sur", "Hospital 20 de Noviembre", "Zapata",
        "Parque de los Venados", "Eje Central", "Ermita", "Mexicaltzingo",
        "Atlalilco", "Culhuacán", "San Andrés Tomatlán", "Lomas Estrella",
        "Calle 11", "Periférico Oriente", "Tezonco", "Olivos", "Nopalera",
        "Zapotitlán", "Tlaltenco", "Tláhuac"]),
    10: ("Línea A", [
        "Pantitlán", "Agrícola Oriental", "Canal de San Juan", "Tepalcates",
        "Guelatao", "Peñón Viejo", "Acatitla", "Santa Marta", "Los Reyes",
        "La Paz"]),
    11: ("Línea B", [
        "Buenavista", "Guerrero", "Garibaldi/Lagunilla", "Lagunilla",
        "Tepito", "Morelos", "San Lázaro", "Ricardo Flores Magón",
        "Romero Rubio", "Oceanía", "Deportivo Oceanía", "Bosque de Aragón",
        "Villa de Aragón", "Nezahualcóyotl", "Impulsora",
        "Río de los Remedios", "Múzquiz", "Ecatepec", "Olímpica",
        "Plaza Aragón", "Ciudad Azteca"]),
}

# Trenes por línea (dados en el enunciado).
TRAINS_PER_LINE = {1: 49, 2: 30, 3: 55, 4: 15, 5: 27, 6: 13, 7: 38,
                   8: 28, 9: 33, 12: 25, 10: 36, 11: 38}

# ---------------------------------------------------------------------------
# 2. Catálogos para datos ficticios
# ---------------------------------------------------------------------------

MALE_NAMES = [
    "JOSÉ", "JUAN", "LUIS", "CARLOS", "JORGE", "MIGUEL", "PEDRO", "FRANCISCO",
    "ALEJANDRO", "RICARDO", "FERNANDO", "EDUARDO", "ROBERTO", "RAÚL", "SERGIO",
    "ARTURO", "JAVIER", "DANIEL", "MARIO", "HÉCTOR", "MANUEL", "ANTONIO",
    "ÓSCAR", "ALBERTO", "GERARDO", "VÍCTOR", "RAFAEL", "ENRIQUE", "MARTÍN",
    "ANDRÉS", "DIEGO", "IVÁN", "OMAR", "ERNESTO", "GUILLERMO", "HUGO",
    "ALFREDO", "ARMANDO", "ISMAEL", "RUBÉN"]
FEMALE_NAMES = [
    "MARÍA", "GUADALUPE", "ANA", "LAURA", "PATRICIA", "LETICIA", "ROSA",
    "VERÓNICA", "ADRIANA", "CLAUDIA", "GABRIELA", "SANDRA", "MÓNICA",
    "ALEJANDRA", "LORENA", "ELIZABETH", "KARLA", "DANIELA", "FERNANDA",
    "MARTHA", "SILVIA", "ANGÉLICA", "BEATRIZ", "NORMA", "YOLANDA", "CAROLINA",
    "DIANA", "ELENA", "LUCÍA", "SOFÍA", "PAOLA", "ROCÍO", "TERESA", "ALICIA",
    "JESSICA", "ARACELI", "MIRIAM", "CRISTINA", "ERIKA", "NANCY"]
SURNAMES = [
    "HERNÁNDEZ", "GARCÍA", "MARTÍNEZ", "LÓPEZ", "GONZÁLEZ", "PÉREZ",
    "RODRÍGUEZ", "SÁNCHEZ", "RAMÍREZ", "CRUZ", "FLORES", "GÓMEZ", "MORALES",
    "VÁZQUEZ", "JIMÉNEZ", "REYES", "DÍAZ", "TORRES", "GUTIÉRREZ", "RUIZ",
    "MENDOZA", "AGUILAR", "ORTIZ", "MORENO", "CASTILLO", "ROMERO", "ÁLVAREZ",
    "MÉNDEZ", "CHÁVEZ", "RIVERA", "JUÁREZ", "RAMOS", "DOMÍNGUEZ", "HERRERA",
    "MEDINA", "CASTRO", "VARGAS", "GUZMÁN", "VELÁZQUEZ", "ROJAS", "LUNA",
    "PALACIOS", "LARA", "DELGADO", "ESTRADA", "SALAZAR", "ÁVILA", "ACOSTA",
    "NAVARRO", "PACHECO"]

# (nombre del estado, clave de entidad usada en la CURP, peso)
STATES = [
    ("Ciudad de México", "DF", 30), ("Estado de México", "MC", 25),
    ("Hidalgo", "HG", 5), ("Puebla", "PL", 5), ("Veracruz", "VZ", 4),
    ("Oaxaca", "OC", 3), ("Guerrero", "GR", 3), ("Michoacán", "MN", 3),
    ("Morelos", "MS", 3), ("Tlaxcala", "TL", 2), ("Querétaro", "QT", 2),
    ("Guanajuato", "GT", 2), ("Jalisco", "JC", 2), ("Chiapas", "CS", 1),
    ("San Luis Potosí", "SP", 1), ("Zacatecas", "ZS", 1),
    ("Nuevo León", "NL", 1), ("Yucatán", "YN", 1), ("Tabasco", "TC", 1),
    ("Sinaloa", "SL", 1), ("Durango", "DG", 1), ("Sonora", "SR", 1),
    ("Chihuahua", "CH", 1), ("Coahuila", "CL", 1), ("Tamaulipas", "TS", 1),
    ("Aguascalientes", "AS", 1), ("Nayarit", "NT", 1), ("Colima", "CM", 1),
    ("Campeche", "CC", 1), ("Quintana Roo", "QR", 1),
    ("Baja California", "BC", 1), ("Baja California Sur", "BS", 1)]

# Marcas: (nombre, años de fabricación posibles, peso)
BRANDS = [
    ("Alstom",     (1969, 2010), 25),
    ("Bombardier", (1984, 2008), 20),
    ("CAF",        (1990, 2025), 20),
    ("Concarril",  (1975, 1995), 20),
    ("CRRC",       (2020, 2025), 15),
]

# Turnos: hora de inicio y fin.
SHIFTS = {"M": ("06:00", "13:00"), "V": ("13:00", "20:00"),
          "N": ("19:00", "24:00")}

SERVICE_TYPES = {
    "Metrobús": [f"Metrobús Línea {i}" for i in range(1, 8)],
    "Trolebús": [f"Trolebús Línea {c}" for c in "ABCDEGIKO"] + ["Trolebús Línea 0"],
    "RTP": [f"RTP Ruta {n}" for n in (2, 11, 12, 33, 34, 52, 57, 59, 107, 113,
                                      116, 161, 162, 163)],
    "Tren Ligero": ["Tren Ligero Tasqueña-Xochimilco"],
    "Tren Suburbano": ["Tren Suburbano Buenavista-Cuautitlán"],
    "Tren Interurbano": ["Tren Interurbano El Insurgente"],
    "Cablebús": ["Cablebús Línea 1", "Cablebús Línea 2", "Cablebús Línea 3"],
    "Mexibús": ["Mexibús Línea 1", "Mexibús Línea 3", "Mexibús Línea 4"],
    "Transporte concesionado": ["Paradero CETRAM Norte", "Paradero CETRAM Sur",
                                "Paradero CETRAM Oriente", "Paradero CETRAM Poniente"],
}

# ---------------------------------------------------------------------------
# 3. Utilidades
# ---------------------------------------------------------------------------

def sql_value(v):
    """Convierte un valor de Python en un literal de SQL."""
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, date):
        return f"'{v.isoformat()}'"
    return "'" + str(v).replace("'", "''") + "'"


def insert_block(table, columns, rows, batch=500):
    """Genera INSERTs de varias filas, en lotes de `batch`."""
    out = [f"\n-- {table}: {len(rows)} filas"]
    for i in range(0, len(rows), batch):
        chunk = rows[i:i + batch]
        values = ",\n".join(
            "  (" + ", ".join(sql_value(v) for v in r) + ")" for r in chunk)
        out.append(f"INSERT INTO {table} ({', '.join(columns)}) VALUES\n{values};")
    return "\n".join(out)


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn")


def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))


def birth_for_age(min_age, max_age):
    """Fecha de nacimiento para que la edad en TODAY esté en [min_age, max_age]."""
    oldest = date(TODAY.year - max_age - 1, TODAY.month, TODAY.day) + timedelta(days=1)
    youngest = date(TODAY.year - min_age, TODAY.month, TODAY.day)
    return random_date(oldest, youngest)


def age(birth):
    return TODAY.year - birth.year - ((TODAY.month, TODAY.day) < (birth.month, birth.day))


def phone():
    return random.choice(["55", "56"]) + "".join(random.choices("0123456789", k=8))


VOWELS = "AEIOU"


def _first_inner(word, letters):
    for c in word[1:]:
        if c in letters:
            return c
    return "X"


used_curps = set()


def make_curp(name, paterno, materno, birth, sex, state_code):
    """CURP con el formato oficial (la homoclave es ficticia)."""
    n, p = strip_accents(name), strip_accents(paterno)
    m = strip_accents(materno) if materno else "X"
    consonants = "BCDFGHJKLMNPQRSTVWXYZ"
    base = (p[0] + _first_inner(p, VOWELS) + m[0] + n[0]
            + birth.strftime("%y%m%d") + sex + state_code
            + _first_inner(p, consonants) + _first_inner(m, consonants)
            + _first_inner(n, consonants))
    pool = "0123456789" if birth.year < 2000 else "ABCDEFGHIJ"
    while True:
        curp = base + random.choice(pool) + random.choice("0123456789")
        if curp not in used_curps:
            used_curps.add(curp)
            return curp


# ---------------------------------------------------------------------------
# 4. Líneas, estaciones, pertenecer
# ---------------------------------------------------------------------------

lines_rows = [(num, name) for num, (name, _) in sorted(LINES.items())]

station_id = {}           # nombre -> número
for num in sorted(LINES):
    for st in LINES[num][1]:
        station_id.setdefault(st, len(station_id) + 1)

pertenecer_rows = [(num, station_id[st], pos)
                   for num in sorted(LINES)
                   for pos, st in enumerate(LINES[num][1], start=1)]

estacion_rows = []
station_hours = {}
for st, sid in station_id.items():
    opening = random.choices(["05:00", "06:00"], weights=[85, 15])[0]
    closing = "24:00"
    station_hours[sid] = (opening, closing)
    boss = (f"{random.choice(MALE_NAMES + FEMALE_NAMES).title()} "
            f"{random.choice(SURNAMES).title()} {random.choice(SURNAMES).title()}")
    estacion_rows.append((sid, boss, st, opening, closing, phone()))

# ---------------------------------------------------------------------------
# 5. Accesos (4 a 6 por estación). En ~35 % de las estaciones, al menos un
#    acceso tiene un horario distinto al de la estación (consulta e).
# ---------------------------------------------------------------------------

acceso_rows = []
for sid, (opening, closing) in station_hours.items():
    n_access = random.randint(4, 6)
    different = random.random() < 0.35
    for a in range(1, n_access + 1):
        if different and a == n_access:
            h = random.choice([("06:00", "22:00"), ("07:00", "21:00"),
                               ("06:00", "23:00"), ("05:30", "22:30")])
        else:
            h = (opening, closing)
        acceso_rows.append((sid, a, h[0], h[1]))

# ---------------------------------------------------------------------------
# 6. Servicios y conexiones (consulta i)
# ---------------------------------------------------------------------------

servicio_rows = []
for kind, names in SERVICE_TYPES.items():
    for nm in names:
        servicio_rows.append((len(servicio_rows) + 1, nm, kind))

conectar_rows = set()
connected_stations = random.sample(sorted(station_id.values()), 70)
for sid in connected_stations:
    for svc in random.sample(servicio_rows, random.randint(1, 3)):
        conectar_rows.add((sid, svc[0]))
conectar_rows = sorted(conectar_rows)

# ---------------------------------------------------------------------------
# 7. Hangares: en ~45 estaciones, con mayoría de estaciones pares (consulta m)
# ---------------------------------------------------------------------------

all_sids = sorted(station_id.values())
even = [s for s in all_sids if s % 2 == 0]
odd = [s for s in all_sids if s % 2 == 1]
hangar_stations = random.sample(even, 32) + random.sample(odd, 13)
hangar_rows = []
for sid in sorted(hangar_stations):
    for _ in range(random.choice([1, 1, 2])):
        hangar_rows.append((len(hangar_rows) + 1, sid))
hangar_ids = [h[0] for h in hangar_rows]

# ---------------------------------------------------------------------------
# 8. Trenes
# ---------------------------------------------------------------------------

trains = []   # dicts
tid = 0
for line in sorted(TRAINS_PER_LINE):
    for _ in range(TRAINS_PER_LINE[line]):
        tid += 1
        brand, (y0, y1), _w = random.choices(BRANDS, weights=[b[2] for b in BRANDS])[0]
        if brand == "Alstom":
            wagons = random.choice([9, 10])           # consulta r
        else:
            wagons = random.choice([6, 9, 9])
        trains.append({"id": tid, "line": line, "brand": brand,
                       "wagons": wagons, "year": random.randint(y0, y1),
                       "status": True})

# Garantizar algunos Bombardier con más de 35 años de servicio (consulta x)
old_bombardier = [t for t in trains if t["brand"] == "Bombardier"][:12]
for t in old_bombardier:
    t["year"] = random.randint(1984, 1990)

# ---------------------------------------------------------------------------
# 9. Reservaciones de hangar (= estancias en reparación)
#    Cada tren tiene al menos una. Se generan sin traslapes por tren.
# ---------------------------------------------------------------------------

reservations = {t["id"]: [] for t in trains}   # id_tren -> [(ini, fin, hangar)]


def free(tid_, start, end):
    """¿El tren está libre de reparaciones entre start y end?"""
    end_cmp = end or date(2100, 1, 1)
    for s, e, _h in reservations[tid_]:
        e_cmp = e or date(2100, 1, 1)
        if start <= e_cmp + timedelta(days=1) and s <= end_cmp + timedelta(days=1):
            return False
    return True


def add_reservation(tid_, start, length):
    end = start + timedelta(days=length) if length is not None else None
    if free(tid_, start, end):
        reservations[tid_].append((start, end, random.choice(hangar_ids)))
        return True
    return False


ids = [t["id"] for t in trains]
by_id = {t["id"]: t for t in trains}

# a) Casos específicos que piden las consultas
for t in random.sample(ids, 40):                      # c: entraron el 07-dic-2025
    add_reservation(t, date(2025, 12, 7), random.randint(3, 25))
for t in random.sample(ids, 40):                      # u: en reparación el 31-oct-2025
    add_reservation(t, random_date(date(2025, 10, 1), date(2025, 10, 28)),
                    random.randint(10, 40))
odd_line_trains = [t["id"] for t in trains if t["line"] % 2 == 1]
for t in random.sample(odd_line_trains, 60):          # g: 1er semestre 2025
    add_reservation(t, random_date(date(2025, 1, 5), date(2025, 6, 10)),
                    random.randint(3, 30))
bombardier = [t["id"] for t in trains if t["brand"] == "Bombardier"]
for t in bombardier:                                   # j: trimestres impares 2024
    q_start = random.choice([date(2024, 1, 1), date(2024, 7, 1)])
    add_reservation(t, random_date(q_start, q_start + timedelta(days=80)),
                    random.randint(3, 20))

# b) Historial aleatorio para todos
for t in ids:
    for _ in range(random.randint(1, 3)):
        add_reservation(t, random_date(date(2024, 1, 1), date(2026, 10, 15)),
                        random.randint(3, 45))

# c) Trenes actualmente en reparación (~12 %): estancia abierta, estatus FALSE
in_repair_now = random.sample(ids, 48)
for t in in_repair_now:
    if add_reservation(t, random_date(date(2026, 11, 15), date(2026, 12, 10)), None):
        by_id[t]["status"] = False

reservar_rows = sorted((t, h, s, e) for t, lst in reservations.items()
                       for s, e, h in lst)
in_repair_now = [t for t in ids if not by_id[t]["status"]]

# ---------------------------------------------------------------------------
# 10. Conductores
# ---------------------------------------------------------------------------

drivers = []   # dicts


def new_driver(sex=None, paterno=None, name=None, min_age=22, max_age=63,
               salary=None, **extra):
    sex = sex or random.choice("HM")
    name = name or random.choice(MALE_NAMES if sex == "H" else FEMALE_NAMES)
    paterno = paterno or random.choice(SURNAMES)
    materno = random.choice(SURNAMES) if random.random() > 0.03 else None
    birth = birth_for_age(min_age, max_age)
    state, code, _w = random.choices(STATES, weights=[s[2] for s in STATES])[0]
    if salary is None:
        salary = round(random.uniform(9_500, 24_000), 2)
    d = {"curp": make_curp(name, paterno, materno, birth, sex, code),
         "name": name, "paterno": paterno, "materno": materno, "sex": sex,
         "salary": salary, "birth": birth, "state": state,
         "shifts": "any", "trains": [], "assigned": True}
    d.update(extra)
    drivers.append(d)
    return d


# Grupos que las consultas necesitan (cada uno con margen sobre 30)
for _ in range(40):   # h: apellido ALONSO y sin tren
    new_driver(paterno="ALONSO", assigned=False)
for _ in range(6):    # ALONSO con tren (para que la consulta h tenga que filtrar)
    new_driver(paterno="ALONSO")
for i in range(40):   # q: SIMÓN y salario bajo
    if i % 2 == 0:
        new_driver(sex="H", name="SIMÓN", salary=round(random.uniform(9_500, 13_000), 2))
    else:
        new_driver(paterno="SIMÓN", salary=round(random.uniform(9_500, 13_000), 2))
for _ in range(40):   # k: mujeres de 35 a 45, solo turno vespertino
    new_driver(sex="M", min_age=36, max_age=44, shifts="V")
for _ in range(40):   # f: mujeres con salario 12,000–15,500 y tren en reparación
    new_driver(sex="M", salary=round(random.uniform(12_100, 15_400), 2),
               repair_group=True)
for _ in range(40):   # p: 25 a 45 años, trenes CAF, turnos M/N
    new_driver(min_age=26, max_age=44, shifts="MN", caf_group=True)

# Resto, hasta 700 conductores; ~25 sin tren
while len(drivers) < 700:
    new_driver(assigned=random.random() > 0.04)

random.shuffle(drivers)

# Asignar trenes a cada conductor
caf_trains = [t["id"] for t in trains if t["brand"] == "CAF"]
for d in drivers:
    if not d["assigned"]:
        continue
    if d.get("repair_group"):
        d["trains"] = [random.choice(in_repair_now)]
    elif d.get("caf_group"):
        d["trains"] = random.sample(caf_trains, 2)
    else:
        line = random.choice(list(TRAINS_PER_LINE))
        pool = [t["id"] for t in trains if t["line"] == line]
        d["trains"] = random.sample(pool, min(len(pool), random.randint(1, 3)))

# ---------------------------------------------------------------------------
# 11. Conducir: turnos entre 2024-01-01 y 2026-12-12
#     - Un conductor no maneja dos trenes el mismo día (UNIQUE curp, fecha).
#     - Un tren no tiene dos conductores en el mismo turno del mismo día.
#     - No se maneja un tren mientras está en reparación.
# ---------------------------------------------------------------------------

def in_repair_on(tid_, day):
    for s, e, _h in reservations[tid_]:
        if s <= day and (e is None or day <= e):
            return True
    return False


busy_train_shift = set()   # (id_tren, fecha, turno)
conducir_rows = []
START, END = date(2024, 1, 1), date(2026, 12, 12)

for d in drivers:
    if not d["trains"]:
        continue
    if d["shifts"] == "V":
        allowed = ["V"]
    elif d["shifts"] == "MN":
        allowed = ["M", "N"]
    else:
        allowed = [random.choice("MVN")] * 3 + ["M", "V", "N"]   # turno preferido
    days_used = set()
    target = random.randint(12, 22)
    # El 1er turno de casi todos cae en el 3er trimestre de 2025 (consulta b)
    attempts = 0
    while len(days_used) < target and attempts < 400:
        attempts += 1
        if not days_used and random.random() < 0.5:
            day = random_date(date(2025, 7, 1), date(2025, 9, 30))
        else:
            day = random_date(START, END)
        if day in days_used:
            continue
        train = random.choice(d["trains"])
        shift = random.choice(allowed)
        if (train, day, shift) in busy_train_shift or in_repair_on(train, day):
            continue
        busy_train_shift.add((train, day, shift))
        days_used.add(day)
        h0, h1 = SHIFTS[shift]
        conducir_rows.append((train, d["curp"], day, h0, h1, shift))

conducir_rows.sort(key=lambda r: (r[2], r[0]))

# ---------------------------------------------------------------------------
# 12. Filas finales
# ---------------------------------------------------------------------------

tren_rows = [(t["id"], t["line"], t["brand"], t["status"], t["wagons"], t["year"])
             for t in trains]
conductor_rows = [(d["curp"], d["name"], d["paterno"], d["materno"], d["sex"],
                   d["salary"], d["birth"], d["state"]) for d in drivers]
telefono_rows = []
for d in drivers:
    for p in {phone() for _ in range(random.randint(1, 3))}:
        telefono_rows.append((d["curp"], p))

# ---------------------------------------------------------------------------
# 13. Escribir el archivo
# ---------------------------------------------------------------------------

blocks = [
    insert_block("linea", ["numero_linea", "nombre"], lines_rows),
    insert_block("estacion", ["numero_estacion", "jefe_estacion", "nombre_estacion",
                              "hora_apertura", "hora_cierre", "telefono"], estacion_rows),
    insert_block("servicio", ["id_servicio", "nombre", "tipo"], servicio_rows),
    insert_block("conductor", ["curp", "nombre", "paterno", "materno", "sexo",
                               "salario", "nacimiento", "estado"], conductor_rows),
    insert_block("tren", ["id_tren", "numero_linea", "marca", "estatus",
                          "vagones", "anio_fabrica"], tren_rows),
    insert_block("pertenecer", ["numero_linea", "numero_estacion", "orden"],
                 pertenecer_rows),
    insert_block("acceso", ["numero_estacion", "numero_acceso", "hora_apertura",
                            "hora_cierre"], acceso_rows),
    insert_block("conectar", ["numero_estacion", "id_servicio"], conectar_rows),
    insert_block("hangar", ["id_hangar", "numero_estacion"], hangar_rows),
    insert_block("telefono", ["curp", "telefono"], telefono_rows),
    insert_block("conducir", ["id_tren", "curp", "fecha", "hora_inicio",
                              "hora_fin", "turno"], conducir_rows),
    insert_block("reservar", ["id_tren", "id_hangar", "fecha_inicio", "fecha_fin"],
                 reservar_rows),
]

header = f"""-- =====================================================================
-- Proyecto final: Metro CDMX
-- dml_metro.sql : poblamiento de la base de datos (Ejercicio 2)
--
-- Generado con un script propio en Python: scripts/generate_dml.py
-- Líneas y estaciones: datos reales del Metro de la CDMX (A = 10, B = 11).
-- Resto de los datos: ficticios, generados con semilla fija.
--
-- Ejecutar DESPUÉS de ddl_metro.sql, sobre las tablas vacías.
-- =====================================================================

SET client_encoding = 'UTF8';

BEGIN;
"""

OUTPUT.write_text(header + "\n".join(blocks) + "\n\nCOMMIT;\n", encoding="utf-8")

counts = {"linea": lines_rows, "estacion": estacion_rows, "servicio": servicio_rows,
          "conductor": conductor_rows, "tren": tren_rows,
          "pertenecer": pertenecer_rows, "acceso": acceso_rows,
          "conectar": conectar_rows, "hangar": hangar_rows,
          "telefono": telefono_rows, "conducir": conducir_rows,
          "reservar": reservar_rows}
total = 0
for table, rows in counts.items():
    print(f"{table:<11} {len(rows):>6}")
    total += len(rows)
print(f"{'TOTAL':<11} {total:>6}")
print(f"Archivo escrito en {OUTPUT}")
