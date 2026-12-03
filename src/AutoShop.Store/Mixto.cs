namespace AutoShop.Store;

// abstract: Mixto no implementa Tipo ni DetalleEspecifico, así que no puede ser concreta (CS0534).
// Deja esa obligación a sus derivadas, como Triciclo.
public abstract class Mixto : Vehiculo
{
    public string TipoCombustible { get; set; } = string.Empty;

    protected Mixto(
        string marca,
        string modelo,
        decimal velocidadMaxima,
        int numeroRuedas,
        string tipoCombustible)
        : base(marca, modelo, velocidadMaxima, numeroRuedas)
    {
        TipoCombustible = tipoCombustible;
    }
}