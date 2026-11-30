namespace AutoShop.Store;
public class Triciclo: Mixto, IInspeccionable
{
    public string TipoManillar { get; set; } = string.Empty;

    public void AsignarRuedas()
    {
        NumeroRuedas = 4;
    }

    public Triciclo()
    {
        
    }

    public Triciclo(string marca, string modelo, decimal velocidadMaxima, string tipoManillar)
        : base(marca, modelo, velocidadMaxima, 3)
    {
        TipoManillar = tipoManillar;
    }

    public Triciclo(string marca, string modelo, decimal velocidadMaxima, string tipoManillar, string tipoCombustible)
        : base(marca, modelo, velocidadMaxima, 3)
    {
        TipoManillar = tipoManillar;
        TipoCombustible = tipoCombustible;
    }

    public void Inspeccionar()
    {
        Console.WriteLine("Inspeccionando Triciclo...");
        Console.WriteLine($"Marca: {Marca}");
        Console.WriteLine($"Modelo: {Modelo}");
        Console.WriteLine($"Velocidad Maxima: {VelovidadMaxima}");
        Console.WriteLine($"Numero de Ruedas: {NumeroRuedas}");
        Console.WriteLine($"Tipo de Manillar: {TipoManillar}");
        Console.WriteLine($"Tipo de Combustible: {TipoCombustible}");
    }
}