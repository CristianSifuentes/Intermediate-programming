namespace AutoShop.Store;

// La "clase Util" bien hecha: estática, con un único propósito y un nombre que lo dice.
// Reúne la validación "debe ser mayor que cero" que antes se repetía en
// VehiculoMotorizado, Camion y Pieza.
public static class Validar
{
    public static decimal MayorQueCero(decimal valor, string nombreParametro)
    {
        if (valor <= 0)
        {
            throw new ArgumentOutOfRangeException(nombreParametro, $"{nombreParametro} debe ser mayor que cero.");
        }

        return valor;
    }
}
