namespace AutoShop.Store;

public class Vehiculo
{
    private decimal _velocidadActual;

    public decimal VelocidadMaxima { get; set; }

    public decimal VelocidadActual
    {
        get => _velocidadActual;
        set
        {
            if (value < 0)
            {
                _velocidadActual = 0;
            }
            else if (value > VelocidadMaxima)
            {
                _velocidadActual = VelocidadMaxima;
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
    }

    public Vehiculo(
        string marca,
        string modelo,
        decimal velocidadMaxima,
        int numeroRuedas)
    {
        Marca = marca;
        Modelo = modelo;
        VelocidadMaxima = velocidadMaxima;
        NumeroRuedas = numeroRuedas;
    }

    public virtual void Acelerar()
    {
        Console.WriteLine("Acelerando vehículo...");
    }
    
    // se agrego un método sobrecargado para acelerar con un incremento específico
    public void Acelerar(decimal incremento) => VelocidadActual += incremento;
}