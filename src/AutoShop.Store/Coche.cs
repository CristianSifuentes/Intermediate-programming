namespace AutoShop.Store;

public sealed class Coche : Vehiculo, IInspeccionable
{
    public string Traccion { get; set; } = string.Empty;

    //firma de un método; el retorno no cuenta
    // el retorno no es parte de la firma del método, por lo que no se puede sobrecargar un método solo 
    // cambiando el tipo de retorno
    // Constructor por defecto
    public Coche()
    {
    }
    // Constructor con parámetros
    // Es sobrecarga del constructor de la clase base Vehiculo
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

    public override string Tipo => "Coche";

    protected override string DetalleEspecifico() => $"tracción {Traccion}";

    public override void Acelerar()
    {
        Console.WriteLine("Acelerando automóvil...");

        
    }

    public void Inspeccionar()
    {
        Console.WriteLine($"Inspeccionando coche: {Marca} {Modelo}");
        Console.WriteLine($"Tracción: {Traccion}");
    }

    // Sobrecarga: mismo nombre, distintos parámetros
    public int Suma(int a, int b) => a + b;
    public string Suma(string a, string b) => a + b;
}