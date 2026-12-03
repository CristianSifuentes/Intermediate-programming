namespace AutoShop.Store;

public class Triciclo : Mixto, IInspeccionable
{
    public string TipoManillar { get; set; } = string.Empty;

    public Triciclo(
        string marca,
        string modelo,
        decimal velocidadMaxima,
        string tipoCombustible,
        string tipoManillar)
        : base(marca, modelo, velocidadMaxima, 3, tipoCombustible)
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

    public void Inspeccionar()
    {
        Console.WriteLine($"Inspeccionando triciclo: {Marca} {Modelo}");
        Console.WriteLine($"Tipo de manillar: {TipoManillar}");
        Console.WriteLine($"Combustible: {TipoCombustible}");
        Console.WriteLine($"Número de ruedas: {NumeroRuedas}");
    }
}