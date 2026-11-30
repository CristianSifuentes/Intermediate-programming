namespace AutoShop.Store;

public class Moto: Vehiculo, IInspeccionable
{
    public int Cilindrada { get; set; }

    public Moto(string marca, string modelo, decimal velocidadMaxima, int numeroRuedas, int cilindrada)
        : base(marca, modelo, velocidadMaxima, numeroRuedas)
    {
        Cilindrada = cilindrada;
    }

    public void Moto()
    {
                
    }
    public override void Acelerar()
    {
        Console.WriteLine("Acelerando Moto...");
    }
    public void Inspeccionar()
    {
        Console.WriteLine("Inspeccionando Moto...");
        Console.WriteLine($"Marca: {Marca}");
        Console.WriteLine($"Modelo: {Modelo}");
        Console.WriteLine($"Velocidad Maxima: {VelovidadMaxima}");
        Console.WriteLine($"Numero de Ruedas: {NumeroRuedas}");
        Console.WriteLine($"Cilindrada: {Cilindrada}");
    }
}