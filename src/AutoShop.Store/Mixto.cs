
namespace AutoShop.Store;
public class Mixto: Vehiculo
{
    public string TipoCombustible { get; set; } = string.Empty;
    
    public Mixto()
    {
        
    }
    public Mixto(string marca, string modelo, decimal velocidadMaxima, int numeroRuedas)
        : base(marca, modelo, velocidadMaxima, numeroRuedas)
    {
    }
}