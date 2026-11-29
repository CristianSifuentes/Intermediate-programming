namespace AutoShop.Store;

public class Vehiculo
{
    public decimal VelovidadMaxima { get; set; } = 0;

    private decimal _velocidadActual  { get; set; }

    public decimal VelocidadActual
    {
        get { return _velocidadActual +2; }
        set
        {
            if (value < 0)
            {
                _velocidadActual = 0;           
            }
            else if (value > VelovidadMaxima)
            {
                _velocidadActual = VelovidadMaxima;
            }
            else
            {
                _velocidadActual = value;
            }
        }
    }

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
    public virtual void Acelerar()
    {
        Console.WriteLine("Acelerando..."); 
    }

}
