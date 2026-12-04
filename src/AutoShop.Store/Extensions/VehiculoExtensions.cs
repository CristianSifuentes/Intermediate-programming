namespace AutoShop.Store.Extensions;

// Extensiones sobre NUESTROS propios tipos.
// Sirven para añadir comportamiento sin tocar la jerarquía (Vehiculo no cambia)
// y solo con lo PÚBLICO: un método de extensión no ve private ni protected.
public static class VehiculoExtensions
{
    // Extiende la clase base: vale para Moto, Coche, Triciclo y Camion.
    // Reutiliza la clase estática Calculadora del paso anterior.
    public static decimal VelocidadMaximaMph(this Vehiculo vehiculo) =>
        Calculadora.KmhAMph(vehiculo.VelocidadMaxima);

    public static bool EsDeportivo(this Vehiculo vehiculo) => vehiculo.VelocidadMaxima >= 250m;

    // Convierte un vehículo en un record con nombre: lo mismo que la proyección anónima
    // new { v.Tipo, v.Marca, Mph = ... }, pero se puede devolver y pasar a otros métodos.
    public static ResumenVehiculo ToResumen(this Vehiculo vehiculo) =>
        new(vehiculo.Tipo, vehiculo.Marca, vehiculo.VelocidadMaximaMph());

    // Extiende una INTERFAZ genérica: cualquier lista, array o consulta de vehículos.
    // Así funciona LINQ por dentro: Where, Select, OrderBy... son métodos de extensión de IEnumerable<T>.
    public static Vehiculo? MasRapido(this IEnumerable<Vehiculo> vehiculos) =>
        vehiculos.MaxBy(v => v.VelocidadMaxima);

    // Extiende la interfaz IInspeccionable: vale para todo lo que se pueda inspeccionar.
    public static void InspeccionarTodos(this IEnumerable<IInspeccionable> elementos)
    {
        foreach (IInspeccionable elemento in elementos)
        {
            elemento.Inspeccionar();
        }
    }
}
