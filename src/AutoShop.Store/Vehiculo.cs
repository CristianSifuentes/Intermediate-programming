namespace AutoShop.Store;

public class Vehiculo
{
    public decimal VelovidadMaxima { get; set; } = 0;
    public int NumeroRuedas { get; set; }
    public string Marca { get; set; } = string.Empty;
    public string Modelo { get; set; } = string.Empty;

    public Vehiculo()
    {
        VelovidadMaxima = 0;
        NumeroRuedas = 0;
        Marca = string.Empty;
        Modelo = string.Empty;
    }

    public Vehiculo(
        string marca, 
        string modelo, 
        decimal velocidadMaxima, 
        int numeroRuedas)
    {
        Marca = marca;
        Modelo = modelo;
        VelovidadMaxima = velocidadMaxima;
        NumeroRuedas = numeroRuedas;
    }

}
