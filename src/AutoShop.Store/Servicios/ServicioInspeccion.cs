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
        // Lección 24: los tipos sin '?' son una PROMESA que comprueba el compilador, no el CLR.
        // Aun así puede llegar null: código sin Nullable activado, 'null!', reflexión o un contenedor
        // de dependencias mal configurado. Mejor fallar AQUÍ, con el nombre del parámetro, que con un
        // NullReferenceException en mitad de una inspección.
        // ThrowIfNull usa [CallerArgumentExpression]: el compilador le pasa el texto "repositorio" solo.
        // (Es lo que el artículo esperaba con 'repositorio!!': esa sintaxis se propuso y se retiró en C# 11.)
        ArgumentNullException.ThrowIfNull(repositorio);
        ArgumentNullException.ThrowIfNull(notificador);
        ArgumentNullException.ThrowIfNull(reloj);
        _repositorio = repositorio;
        _notificador = notificador;
        _reloj = reloj;
    }

    public InformeInspeccion Inspeccionar(string matriculaEntrada, IReadOnlyList<string> defectos, string emailDueno)
    {
        ArgumentNullException.ThrowIfNull(defectos);
        ArgumentException.ThrowIfNullOrWhiteSpace(emailDueno);

        // Lección 20: la matrícula se valida y normaliza con una expresión regular ("1234-bcd" → "1234 BCD").
        // Lección 22: ahora a través del tipo Matricula (TryParse usa esa misma regex).
        if (!Matricula.TryParse(matriculaEntrada, null, out Matricula matricula))
        {
            throw new ArgumentException($"'{matriculaEntrada}' no es una matrícula válida (formato 1234 BCD).", nameof(matriculaEntrada));
        }
        // A partir de aquí, 'matricula' se pasa a métodos que piden string (Buscar, GuardarInspeccion...)
        // sin escribir nada: la conversión implícita Matricula → string lo hace sola.

        // Lección 24: '??' + 'throw' (expresión throw, C# 7): o hay vehículo, o se lanza. Después de esta
        // línea el compilador SABE que 'vehiculo' no es null (es VehiculoMotorizado, sin '?').
        VehiculoMotorizado vehiculo = _repositorio.Buscar(matricula)
            ?? throw new VehiculoNoEncontradoException(matricula);

        vehiculo.Inspeccionar();

        // Lección 32 · Asignación condicional nula (C# 14): 'a?.B = valor' asigna SOLO si 'a' no es null.
        // Un vehículo puede no tener propietario registrado (Propietario es Cliente?). Si lo tiene y aún no
        // conocíamos su email, se guarda el que nos han dado. Antes de C# 14:
        //   if (vehiculo.Propietario is not null) { vehiculo.Propietario.Email ??= emailDueno; }
        vehiculo.Propietario?.Email ??= emailDueno;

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

            // También con asignación compuesta (+=, -=, ??=...). Con ++ no: CS1059 (laboratorio 32).
            vehiculo.Propietario?.AvisosRecibidos += 1;
        }

        return new InformeInspeccion(matricula, aprobado, ahora, limite, defectos);
    }
}
