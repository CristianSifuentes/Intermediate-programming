namespace AutoShop.Store;

public class Moto : Vehiculo, IInspeccionable
{
    public int Cilindrada { get; set; }

    public Moto(
        string marca,
        string modelo,
        decimal velocidadMaxima,
        int numeroRuedas,
        int cilindrada)
        : base(marca, modelo, velocidadMaxima, numeroRuedas)
    {
        Cilindrada = cilindrada;
    }

    public override void Acelerar()
    {
        Console.WriteLine("Acelerando motocicleta...");
    }

    public void Inspeccionar()
    {
        Console.WriteLine($"Inspeccionando motocicleta: {Marca} {Modelo}");
        Console.WriteLine($"Cilindrada: {Cilindrada} cc");
    }
}