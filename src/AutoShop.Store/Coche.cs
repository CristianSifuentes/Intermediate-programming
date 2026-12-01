namespace AutoShop.Store;

public class Coche : Vehiculo, IInspeccionable
{
    public string Traccion { get; set; } = string.Empty;

    public Coche(
        string marca,
        string modelo,
        decimal velocidadMaxima,
        int numeroRuedas,
        string traccion)
        : base(marca, modelo, velocidadMaxima, numeroRuedas)
    {
        Traccion = traccion;
    }

    public override void Acelerar()
    {
        Console.WriteLine("Acelerando automóvil...");
    }

    public void Inspeccionar()
    {
        Console.WriteLine($"Inspeccionando coche: {Marca} {Modelo}");
        Console.WriteLine($"Tracción: {Traccion}");
    }
}