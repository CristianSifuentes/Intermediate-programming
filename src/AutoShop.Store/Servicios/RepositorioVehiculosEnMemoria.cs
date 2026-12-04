namespace AutoShop.Store;

// Implementación REAL (sencilla) del repositorio, para la aplicación de consola.
// En la lección 30 (stub, fake, mock) se verá que esto, usado en un test, es un "fake":
// una implementación de verdad, pero simplificada (memoria en vez de base de datos).
public sealed class RepositorioVehiculosEnMemoria : IRepositorioVehiculos
{
    private readonly Dictionary<string, VehiculoMotorizado> _vehiculos = new(StringComparer.OrdinalIgnoreCase);
    private readonly List<string> _historial = new();

    public IReadOnlyList<string> Historial => _historial;

    // Se guarda normalizada ("1234 BCD") para que "1234bcd" y "1234-BCD" encuentren el mismo vehículo.
    public void Registrar(string matricula, VehiculoMotorizado vehiculo) =>
        _vehiculos[Patrones.NormalizarMatricula(matricula) ?? throw new ArgumentException("Matrícula inválida.", nameof(matricula))] = vehiculo;

    public VehiculoMotorizado? Buscar(string matricula) => _vehiculos.GetValueOrDefault(matricula);

    public void GuardarInspeccion(string matricula, bool aprobado, DateTimeOffset fecha) =>
        _historial.Add($"{fecha:yyyy-MM-dd} {matricula}: {(aprobado ? "favorable" : "desfavorable")}");
}
