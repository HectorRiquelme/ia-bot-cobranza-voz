"""Generador de scripts de cobranza personalizados en espanol (contexto chileno)."""

from .models import Deudor


def _formatear_clp(monto: float) -> str:
    entero = int(round(monto))
    s = f"{entero:,}".replace(",", ".")
    return f"${s} CLP"


def _tono_por_mora(dias: int) -> str:
    if dias <= 15:
        return "amistoso"
    if dias <= 45:
        return "formal"
    if dias <= 90:
        return "urgente"
    return "prejuridico"


def generar_script(deudor: Deudor) -> str:
    tono = _tono_por_mora(deudor.dias_mora)
    monto_fmt = _formatear_clp(deudor.monto_clp)
    nombre = deudor.nombre.split()[0] if deudor.nombre else "estimado cliente"
    saludo = f"Buenos dias, {nombre}. Le saluda el departamento de cobranzas."

    if tono == "amistoso":
        cuerpo = (
            f"Le contactamos para recordarle amablemente que tiene una cuota pendiente "
            f"por un monto de {monto_fmt}, con {deudor.dias_mora} dias de atraso. "
            f"Entendemos que pueden ocurrir imprevistos, por lo que le invitamos a "
            f"regularizar su situacion a la brevedad para evitar cargos adicionales."
        )
    elif tono == "formal":
        cuerpo = (
            f"Le informamos que registra una deuda vencida por {monto_fmt}, con "
            f"{deudor.dias_mora} dias de mora. Le solicitamos ponerse al dia en un "
            f"plazo maximo de 5 dias habiles para evitar el traspaso de su caso al "
            f"area de cobranza judicial."
        )
    elif tono == "urgente":
        cuerpo = (
            f"Su deuda actual asciende a {monto_fmt} con {deudor.dias_mora} dias de "
            f"mora. Es urgente que regularice su situacion. De lo contrario, "
            f"procederemos con el reporte a los sistemas de informacion comercial "
            f"(DICOM) y el inicio de acciones de cobro."
        )
    else:
        cuerpo = (
            f"Su cuenta presenta una deuda impaga por {monto_fmt} con "
            f"{deudor.dias_mora} dias de morosidad. Su caso sera derivado al "
            f"departamento legal para iniciar gestion prejudicial. Esta es su "
            f"ultima oportunidad de llegar a un acuerdo de pago directo."
        )

    cierre = (
        "Por favor, contactenos al 600 123 4567 o acerquese a cualquiera de "
        "nuestras sucursales para coordinar su pago. Muchas gracias por su atencion."
    )

    return f"{saludo} {cuerpo} {cierre}"
