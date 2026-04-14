"""Datos mock: 50 deudores ficticios chilenos con montos en CLP."""

import random

NOMBRES_CHILENOS = [
    "Javiera Gonzalez Perez", "Matias Rojas Munoz", "Camila Fernandez Soto",
    "Diego Martinez Castro", "Valentina Silva Araya", "Sebastian Morales Nunez",
    "Constanza Reyes Vergara", "Felipe Tapia Pizarro", "Antonia Herrera Lagos",
    "Benjamin Contreras Vidal", "Isidora Pizarro Diaz", "Vicente Castillo Araneda",
    "Martina Sepulveda Bravo", "Tomas Fuentes Carrasco", "Emilia Saavedra Rojas",
    "Maximiliano Vargas Henriquez", "Florencia Navarro Salinas", "Nicolas Cortes Miranda",
    "Catalina Espinoza Ramirez", "Agustin Parra Cisternas", "Francisca Cabrera Poblete",
    "Cristobal Miranda Vera", "Amanda Ortega Bustos", "Lucas Alarcon Jara",
    "Renata Riquelme Astudillo", "Joaquin Olivares Meza", "Maite Valenzuela Orellana",
    "Gaspar Sandoval Quezada", "Antonella Villalobos Yanez", "Ignacio Aguilar Cerda",
    "Trinidad Romero Leiva", "Cristian Pino Escobar", "Fernanda Moya Munoz",
    "Pedro Quintana Palma", "Javiera Torres Acuna", "Rodrigo Gutierrez Farias",
    "Paula Lopez Mardones", "Alejandro Vasquez Pavez", "Daniela Riveros Alvarado",
    "Mauricio Bravo Becerra", "Macarena Solis Zuniga", "Esteban Garrido Toro",
    "Pilar Canales Ibarra", "Jose Barria Guerrero", "Roxana Peralta Soto",
    "Gonzalo Arenas Valdivia", "Rocio Ulloa Pozo", "Victor Cardenas Oyarzun",
    "Monserrat Carvajal Aravena", "Hernan Salas Opazo",
]


def _telefono_chile() -> str:
    return f"+569 {random.randint(1000, 9999)} {random.randint(1000, 9999)}"


def _monto_clp() -> float:
    # Montos entre 50.000 y 3.500.000 CLP, en multiplos de 1000
    return float(random.randint(50, 3500) * 1000)


def _dias_mora() -> int:
    # Distribuye entre leve, medio, alto
    bucket = random.choices(["leve", "medio", "alto", "critico"], weights=[35, 35, 20, 10])[0]
    if bucket == "leve":
        return random.randint(1, 15)
    if bucket == "medio":
        return random.randint(16, 45)
    if bucket == "alto":
        return random.randint(46, 90)
    return random.randint(91, 180)


def generar_deudores_mock(n: int = 50, semilla: int = 42):
    random.seed(semilla)
    nombres = NOMBRES_CHILENOS[:]
    random.shuffle(nombres)
    if len(nombres) < n:
        extras = [f"Cliente Ficticio {i}" for i in range(n - len(nombres))]
        nombres += extras
    return [
        {
            "nombre": nombres[i],
            "telefono": _telefono_chile(),
            "monto_clp": _monto_clp(),
            "dias_mora": _dias_mora(),
        }
        for i in range(n)
    ]
