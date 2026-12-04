namespace AutoShop.Store;

// Resultado de una inspección (record: datos inmutables con igualdad por valor, lección 10).
public sealed record InformeInspeccion(
    string Matricula,
    bool Aprobado,
    DateTimeOffset Fecha,
    DateTimeOffset? FechaLimiteReparacion,
    IReadOnlyList<string> Defectos);

public sealed class VehiculoNoEncontradoException : AutoShopException
{
    public string Matricula { get; } = string.Empty;

    public VehiculoNoEncontradoException()
    {
    }

    public VehiculoNoEncontradoException(string matricula) : base($"No hay ningún vehículo con matrícula {matricula}.")
    {
        Matricula = matricula;
    }

    public VehiculoNoEncontradoException(string message, Exception innerException) : base(message, innerException)
    {
    }
}

// Lección 18 · La clase que se prueba CON MOCKS (el ArticulosServicio del artículo).
//
// Tiene LÓGICA propia (qué es aprobar, cuándo avisar, qué plazo dar) y tres DEPENDENCIAS que
// recibe en el constructor (inyección de dependencias "a mano"):
//   IRepositorioVehiculos → datos
//   INotificador          → efectos hacia fuera (emails)
//   TimeProvider          → la hora
// Un test unitario prueba la lógica y SIMULA las tres: sin base de datos, sin emails y con una hora fija.
public sealed class ServicioInspeccion
{
    public static readonly TimeSpan PlazoReparacion = TimeSpan.FromDays(30);

    private readonly IRepositorioVehiculos _repositorio;
    private readonly INotificador _notificador;
    private readonly TimeProvider _reloj;

    public ServicioInspeccion(IRepositorioVehiculos repositorio, INotificador notificador, TimeProvider reloj)
    {
        _repositorio = repositorio;
        _notificador = notificador;
        _reloj = reloj;
    }

    public InformeInspeccion Inspeccionar(string matriculaEntrada, IReadOnlyList<string> defectos, string emailDueno)
    {
        // Lección 20: la matrícula se valida y normaliza con una expresión regular ("1234-bcd" → "1234 BCD").
        string matricula = Patrones.NormalizarMatricula(matriculaEntrada)
            ?? throw new ArgumentException($"'{matriculaEntrada}' no es una matrícula válida (formato 1234 BCD).", nameof(matriculaEntrada));

        VehiculoMotorizado vehiculo = _repositorio.Buscar(matricula)
            ?? throw new VehiculoNoEncontradoException(matricula);

        vehiculo.Inspeccionar();

        DateTimeOffset ahora = _reloj.GetUtcNow();
        bool aprobado = defectos.Count == 0;
        DateTimeOffset? limite = aprobado ? null : ahora + PlazoReparacion;

        _repositorio.GuardarInspeccion(matricula, aprobado, ahora);

        // Solo se avisa si hay algo que reparar.
        if (!aprobado)
        {
            _notificador.Enviar(
                emailDueno,
                $"{vehiculo.Marca} {vehiculo.Modelo} ({matricula}) no ha superado la inspección: " +
                $"{string.Join(", ", defectos)}. Plazo para repararlo: {limite:dd/MM/yyyy}.");
        }

        return new InformeInspeccion(matricula, aprobado, ahora, limite, defectos);
    }
}
