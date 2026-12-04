namespace AutoShop.Store;

// Clase abstracta: un "vehículo genérico" no existe; solo existen motos, coches, camiones...
// new Vehiculo() da CS0144. Sirve como tipo de variable y como base del código común.
public abstract class Vehiculo
{
    private decimal _velocidadActual;

    // Campo estático: existe UNA sola copia para toda la clase, no una por objeto.
    // Todos los vehículos (motos, coches, camiones...) comparten este contador.
    private static int _totalCreados;

    // Propiedad estática: se lee con el nombre de la clase, Vehiculo.TotalCreados.
    public static int TotalCreados => _totalCreados;

    // Método estático en una clase NO estática: no necesita ningún vehículo concreto.
    // Desde aquí NO se puede usar Marca, Modelo ni this (CS0120): no hay objeto.
    public static string Resumen() => $"Vehículos creados: {_totalCreados}";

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

    // ------------------------------------------------------------------------
    // Encapsulamiento: el velocímetro (ejemplo del artículo, corregido)
    // ------------------------------------------------------------------------
    // Los velocímetros reales marcan un poco MÁS de la velocidad real. Ese detalle queda
    // encapsulado: quien mira el velocímetro solo ve VelocidadMarcada, no sabe de dónde sale el +2.
    //
    // El artículo mete el +2 en el GET de VelocidadActual:
    //     set => _velocidadActual = value;   get => _velocidadActual + 2;
    // Eso rompe una regla básica de las propiedades: lo que guardas es lo que lees.
    //     v.VelocidadActual = 100;  v.VelocidadActual  → 102   (¡sorpresa!)
    //     v.VelocidadActual += 10;  → ahora vale 112, no 110 (se suma el error al guardar)
    // Por eso el valor real y el valor mostrado son DOS propiedades distintas.
    //
    // internal: visible en todo AutoShop.Store (y en AutoShop.Tests por InternalsVisibleTo),
    // pero NO en AutoShop.App. Es un detalle de calibración, no parte del contrato público.
    internal const decimal ErrorVelocimetro = 2m;

    // Propiedad calculada de solo lectura: no tiene campo propio, se recalcula en cada lectura.
    // Parado (0 km/h) el velocímetro marca 0, no 2.
    public decimal VelocidadMarcada => VelocidadActual == 0 ? 0 : VelocidadActual + ErrorVelocimetro;

    public int NumeroRuedas { get; set; }

    public string Marca { get; set; } = string.Empty;

    public string Modelo { get; set; } = string.Empty;

    // protected: solo las derivadas pueden llamar a los constructores (vía : base(...)).
    protected Vehiculo()
    {
        _totalCreados++;   // un constructor de instancia SÍ puede tocar lo estático
    }

    protected Vehiculo(
        string marca,
        string modelo,
        decimal velocidadMaxima,
        int numeroRuedas)
        : this()   // reutiliza el constructor que cuenta, para no contar dos veces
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