namespace AutoShop.Store;

// Clase abstracta: representa un concepto incompleto.
// - No se puede instanciar: new VehiculoMotorizado(...) da CS0144.
// - Puede tener estado, constructores y métodos con código (como una clase normal).
// - Puede declarar métodos abstractos: sin cuerpo, cada derivada está obligada a implementarlos.
public abstract class VehiculoMotorizado : Vehiculo
{
    public decimal PotenciaMotor { get; }          // caballos de fuerza (hp)
    public string TipoCombustible { get; }

    // protected set: solo esta clase y sus derivadas cambian el estado del motor.
    public bool MotorEncendido { get; protected set; }

    // protected: solo las derivadas pueden llamarlo (a través de : base(...)).
    protected VehiculoMotorizado(
        string marca,
        string modelo,
        decimal velocidadMaxima,
        int numeroRuedas,
        decimal potenciaMotor,
        string tipoCombustible)
        : base(marca, modelo, velocidadMaxima, numeroRuedas)
    {
        if (potenciaMotor <= 0)
        {
            throw new ArgumentOutOfRangeException(nameof(potenciaMotor), "La potencia debe ser mayor que cero.");
        }

        PotenciaMotor = potenciaMotor;
        TipoCombustible = tipoCombustible;
    }

    // Método abstracto: la base dice QUÉ hay que hacer; cada vehículo decide CÓMO.
    public abstract void Arrancar();

    // Método concreto: todas las derivadas lo heredan tal cual.
    public void Apagar()
    {
        MotorEncendido = false;
        VelocidadActual = 0;
        Console.WriteLine($"{Marca} {Modelo}: motor apagado.");
    }
}
