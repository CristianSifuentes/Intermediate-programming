namespace AutoShop.Store;

public class Mixto : Vehiculo
{
    public string TipoCombustible { get; set; } = string.Empty;

    public Mixto(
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