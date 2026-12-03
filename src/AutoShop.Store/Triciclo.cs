namespace AutoShop.Store;

// Antes heredaba de Mixto, que solo aportaba TipoCombustible.
// Ahora ese dato está en VehiculoMotorizado, y Mixto ya no hace falta.
public class Triciclo : VehiculoMotorizado
{
    public string TipoManillar { get; set; } = string.Empty;

    public Triciclo(
        string marca,
        string modelo,
        decimal velocidadMaxima,
        decimal potenciaMotor,
        string tipoCombustible,
        string tipoManillar)
        : base(marca, modelo, velocidadMaxima, 3, potenciaMotor, tipoCombustible)
    {
        TipoManillar = tipoManillar;
    }

    public void AsignarRuedas()
    {
        NumeroRuedas = 3;
    }

    public override string Tipo => "Triciclo";

    protected override string DetalleEspecifico() => $"{TipoCombustible}, manillar {TipoManillar}";

    public override void Acelerar()
    {
        Console.WriteLine("Acelerando triciclo...");
    }

    public override void Arrancar()
    {
        MotorEncendido = true;
        Console.WriteLine($"Arrancando triciclo {Marca} {Modelo}: motor {TipoCombustible}.");
    }

    public override void Inspeccionar()
    {
        Console.WriteLine($"Inspeccionando triciclo: {Marca} {Modelo}");
        Console.WriteLine($"Tipo de manillar: {TipoManillar}");
        Console.WriteLine($"Combustible: {TipoCombustible}");
        Console.WriteLine($"Número de ruedas: {NumeroRuedas}");
    }
}