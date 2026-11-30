namespace AutoShop.Store;

public class Coche: Vehiculo, IInspeccionable
{
    public string  Traccion { get; set; } = string.Empty;


    public Coche(string marca, string modelo, decimal velocidadMaxima, int numeroRuedas, string traccion)
        : base(marca, modelo, velocidadMaxima, numeroRuedas)
    {
        Traccion = traccion;
    }
    public void Inspeccionar()
    {
        Console.WriteLine("Inspeccionando Coche...");
        Console.WriteLine($"Marca: {Marca}");
        Console.WriteLine($"Modelo: {Modelo}");
        Console.WriteLine($"Velocidad Maxima: {VelovidadMaxima}");
        Console.WriteLine($"Numero de Ruedas: {NumeroRuedas}");
        Console.WriteLine($"Traccion: {Traccion}");
    }
}