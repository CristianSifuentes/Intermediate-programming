namespace AutoShop.Store;

public sealed class Coche : VehiculoMotorizado
{
    public string Traccion { get; set; } = string.Empty;

    //firma de un método; el retorno no cuenta
    // el retorno no es parte de la firma del método, por lo que no se puede sobrecargar un método solo 
    // cambiando el tipo de retorno
    // Constructor por defecto.
    // VehiculoMotorizado no tiene constructor vacío (exige una potencia válida),
    // así que este encadena con : this(...) al otro constructor de Coche con valores por defecto.
    public Coche()
        : this(string.Empty, string.Empty, 0m, 4, 100m, "Gasolina", string.Empty)
    {
    }

    // Constructor con parámetros: es otra sobrecarga del constructor de Coche,
    // que llama al de la clase base con : base(...).
    public Coche(
        string marca,
        string modelo,
        decimal velocidadMaxima,
        int numeroRuedas,
        decimal potenciaMotor,
        string tipoCombustible,
        string traccion)
        : base(marca, modelo, velocidadMaxima, numeroRuedas, potenciaMotor, tipoCombustible)
    {
        Traccion = traccion;
    }

    public override string Tipo => "Coche";

    protected override string DetalleEspecifico() => $"tracción {Traccion}";

    public override void Acelerar()
    {
        Console.WriteLine("Acelerando automóvil...");

        
    }

    public override void Arrancar()
    {
        MotorEncendido = true;
        Console.WriteLine($"Arrancando coche {Marca} {Modelo}: motor {TipoCombustible} de {PotenciaMotor} hp.");
    }

    public override void Inspeccionar()
    {
        Console.WriteLine($"Inspeccionando coche: {Marca} {Modelo}");
        Console.WriteLine($"Tracción: {Traccion}");
    }

    // Sobrecarga: mismo nombre, distintos parámetros
    public int Suma(int a, int b) => a + b;
    public string Suma(string a, string b) => a + b;
}