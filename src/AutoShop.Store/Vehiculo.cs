namespace AutoShop.Store;

// Clase abstracta: un "vehículo genérico" no existe; solo existen motos, coches, camiones...
// new Vehiculo() da CS0144. Sirve como tipo de variable y como base del código común.
public abstract class Vehiculo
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

    // protected: solo las derivadas pueden llamar a los constructores (vía : base(...)).
    protected Vehiculo()
    {
    }

    protected Vehiculo(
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

    // Propiedad abstracta: sin implementación; cada derivada está obligada a darla.
    public abstract string Tipo { get; }

    // Método plantilla: el formato es común (vive aquí) y el detalle lo aporta cada derivada.
    public string MostrarInformacion() =>
        $"[{Tipo}] {Marca} {Modelo} · {VelocidadMaxima} km/h · {NumeroRuedas} ruedas · {DetalleEspecifico()}";

    // protected abstract: obligatorio en las derivadas, pero invisible desde fuera de la jerarquía.
    // Al sobrescribirlo, la derivada debe mantener protected (cambiarlo da CS0507).
    protected abstract string DetalleEspecifico();

    // virtual (no abstract): hay un comportamiento por defecto que las derivadas PUEDEN cambiar.
    public virtual void Acelerar()
    {
        Console.WriteLine("Acelerando vehículo...");
    }
    
    // se agrego un método sobrecargado para acelerar con un incremento específico
    public void Acelerar(decimal incremento) => VelocidadActual += incremento;
}