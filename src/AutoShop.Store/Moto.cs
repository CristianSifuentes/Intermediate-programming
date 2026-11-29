namespace AutoShop.Store;

public class Moto: Vehiculo
{
    public int Cilindrada { get; set; }

    public Moto(string marca, string modelo, decimal velocidadMaxima, int numeroRuedas, int cilindrada)
        : base(marca, modelo, velocidadMaxima, numeroRuedas)
    {
        Cilindrada = cilindrada;
    }
    public override void Acelerar()
    {
        Console.WriteLine("Acelerando Moto...");
    }
}