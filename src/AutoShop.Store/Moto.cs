namespace AutoShop.Store;

public class Moto : VehiculoMotorizado, IEvaluable
{
    // Las propiedades permiten establecer información común entre diferentes clases.
    public int Cilindrada { get; set; }
    public bool EstaAprobado { get; private set; }
    public DateTime FechaEvaluacion { get; private set; }
    public string Observaciones { get; private set; } = string.Empty;

    public DateTime FechaInspeccion { get; private set; }

    public Moto(
        string marca,
        string modelo,
        decimal velocidadMaxima,
        int numeroRuedas,
        decimal potenciaMotor,
        string tipoCombustible,
        int cilindrada)
        : base(marca, modelo, velocidadMaxima, numeroRuedas, potenciaMotor, tipoCombustible)
    {
        Cilindrada = cilindrada;
    }

    public override string Tipo => "Moto";

    protected override string DetalleEspecifico() => $"{Cilindrada} cc";

    public override void Acelerar()
    {
        Console.WriteLine("Acelerando motocicleta...");
    }

    public override void Arrancar()
    {
        MotorEncendido = true;
        Console.WriteLine($"Arrancando moto {Marca} {Modelo}: {Cilindrada} cc, {PotenciaMotor} hp.");
    }

    public override void Inspeccionar()
    {
        FechaInspeccion = DateTime.Now;
        Console.WriteLine($"Inspeccionando motocicleta: {Marca} {Modelo}");
        Console.WriteLine($"Cilindrada: {Cilindrada} cc");
    }

    public void Evaluar(bool aprobado, string observaciones)
    {
        EstaAprobado = aprobado;
        Observaciones = observaciones;
        FechaEvaluacion = DateTime.Now;
    }
    
    // Paso 3: encadenar sobrecargas; qué entra en la interfaz
    public void Evaluar(bool aprobado){

        Evaluar(aprobado, "Evaluación realizada");

    }
    public void Evaluar(IRegistroInspeccion registro)
    {
       Evaluar(true, "Evaluación realizada");
    }


}