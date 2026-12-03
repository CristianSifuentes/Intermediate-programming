namespace AutoShop.Store;

public class Camion : VehiculoMotorizado
{
    public decimal CapacidadCarga { get; }         // kilogramos
    public int NumeroEjes { get; }

    // Encapsulamiento: la carga solo cambia con Cargar() y Descargar().
    public decimal CargaActual { get; private set; }

    public Camion(
        string marca,
        string modelo,
        decimal velocidadMaxima,
        decimal potenciaMotor,
        string tipoCombustible,
        decimal capacidadCarga,
        int numeroEjes)
        // Un camión lleva 2 ruedas en el eje delantero y 4 en cada eje trasero.
        : base(marca, modelo, velocidadMaxima, 2 + (numeroEjes - 1) * 4, potenciaMotor, tipoCombustible)
    {
        if (numeroEjes < 2)
        {
            throw new ArgumentOutOfRangeException(nameof(numeroEjes), "Un camión necesita al menos 2 ejes.");
        }

        if (capacidadCarga <= 0)
        {
            throw new ArgumentOutOfRangeException(nameof(capacidadCarga), "La capacidad de carga debe ser mayor que cero.");
        }

        CapacidadCarga = capacidadCarga;
        NumeroEjes = numeroEjes;
    }

    public override string Tipo => "Camión";

    protected override string DetalleEspecifico() =>
        $"{NumeroEjes} ejes, {PotenciaMotor} hp, carga {CargaActual}/{CapacidadCarga} kg";

    // Obligatorio: si se omite, el compilador da CS0534 (no implementa el miembro abstracto).
    // sealed override: una clase que herede de Camion no podrá volver a sobrescribir Arrancar().
    public sealed override void Arrancar()
    {
        MotorEncendido = true;
        Console.WriteLine($"Arrancando camión {Marca} {Modelo}: motor {TipoCombustible} de {PotenciaMotor} hp.");
    }

    public override void Acelerar()
    {
        Console.WriteLine(CargaActual > CapacidadCarga / 2
            ? "Acelerando camión despacio (va cargado)..."
            : "Acelerando camión...");
    }

    public void Cargar(decimal kilos)
    {
        if (kilos <= 0)
        {
            throw new ArgumentOutOfRangeException(nameof(kilos), "La carga debe ser mayor que cero.");
        }

        if (CargaActual + kilos > CapacidadCarga)
        {
            throw new InvalidOperationException(
                $"No caben {kilos} kg: carga actual {CargaActual} kg de {CapacidadCarga} kg.");
        }

        CargaActual += kilos;
    }

    public void Descargar() => CargaActual = 0;

    public override void Inspeccionar()
    {
        Console.WriteLine($"Inspeccionando camión: {Marca} {Modelo}");
        Console.WriteLine($"Ejes: {NumeroEjes} ({NumeroRuedas} ruedas), carga: {CargaActual}/{CapacidadCarga} kg");
    }
}
