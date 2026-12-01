class Docente:
    def __init__(self, nombre, identificacion):
        self.nombre = nombre
        self.identificacion = identificacion

    def consultar_disponibilidad(self, aulas, fecha, hora_inicio, hora_fin):
        print(f"\nDocente: {self.nombre}")
        print(f"Consultando aulas para el {fecha}")
        print(f"Horario: {hora_inicio} - {hora_fin}")
        print("\nAulas disponibles:")

        disponibles = 0

        for aula in aulas:
            if aula.esta_disponible(fecha, hora_inicio, hora_fin):
                print(
                    f"- {aula.codigo} | "
                    f"Capacidad: {aula.capacidad} | "
                    f"Ubicación: {aula.ubicacion}"
                )
                disponibles += 1

        if disponibles == 0:
            print("No existen aulas disponibles.")


class Aula:
    def __init__(self, codigo, capacidad, ubicacion):
        self.codigo = codigo
        self.capacidad = capacidad
        self.ubicacion = ubicacion
        self.reservas = []
    def mostrar_informacion(self):
        print("\n--- INFORMACIÓN DEL AULA ---")
        print(f"Código: {self.codigo}")
        print(f"Capacidad: {self.capacidad} estudiantes")
        print(f"Ubicación: {self.ubicacion}")    

    def esta_disponible(self, fecha, hora_inicio, hora_fin):
        for reserva in self.reservas:
            if reserva.fecha == fecha:
                if (
                    hora_inicio < reserva.hora_fin
                    and hora_fin > reserva.hora_inicio
                ):
                    return False

        return True

    def agregar_reserva(self, reserva):
        if self.esta_disponible(
            reserva.fecha,
            reserva.hora_inicio,
            reserva.hora_fin
        ):
            self.reservas.append(reserva)
            print(f"Reserva registrada en el aula {self.codigo}")
            return True

        print(f"Conflicto: el aula {self.codigo} ya está ocupada.")
        return False
    
    def consultar_reservas_por_fecha(self, fecha):
        print(f"\nReservas del aula {self.codigo} para el {fecha}:")

        encontradas = 0

        for reserva in self.reservas:
            if reserva.fecha == fecha:
                print(f"- {reserva.hora_inicio} - {reserva.hora_fin}")
                encontradas += 1

        if encontradas == 0:
            print("No existen reservas para esta fecha.")


class Reserva:
    def __init__(self, fecha, hora_inicio, hora_fin):
        if hora_inicio >= hora_fin:
            raise ValueError("La hora de inicio debe ser anterior a la hora de fin.")

        self.fecha = fecha
        self.hora_inicio = hora_inicio
        self.hora_fin = hora_fin

    def verificar_conflicto(self, aula):
        return not aula.esta_disponible(
            self.fecha,
            self.hora_inicio,
            self.hora_fin
        )


# CREACION DE OBJETOS

docente1 = Docente("Carlos Perez", "12345")

aula1 = Aula("A101", 30, "Edificio A")
aula2 = Aula("B202", 25, "Edificio B")
aula3 = Aula("C303", 40, "Edificio C")
print("\nCONSULTA DE INFORMACIÓN DE LAS AULAS")

aula1.mostrar_informacion()
aula2.mostrar_informacion()
aula3.mostrar_informacion()


# REGISTRO DE RESERVAS

reserva1 = Reserva("2026-11-26", "08:00", "10:00")
reserva2 = Reserva("2026-11-26", "10:00", "12:00")

aula1.agregar_reserva(reserva1)
aula2.agregar_reserva(reserva2)


# CONSULTA DE DISPONIBILIDAD

lista_aulas = [aula1, aula2, aula3]

docente1.consultar_disponibilidad(
    lista_aulas,
    "2026-11-26",
    "08:00",
    "09:00"
)


# VERIFICAR CONFLICTO

nueva_reserva = Reserva("2026-11-26", "08:30", "09:30")

print("\n¿Existe conflicto en el aula A101?")
print(nueva_reserva.verificar_conflicto(aula1))

# CONSULTA DE RESERVAS POR FECHA

aula1.consultar_reservas_por_fecha("2026-11-26")
aula1.consultar_reservas_por_fecha("2026-11-27")