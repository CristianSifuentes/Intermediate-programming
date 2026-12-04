using System.Diagnostics.CodeAnalysis;

namespace AutoShop.Store;

// Lección 25 · Una COLA del dominio: los vehículos que esperan turno en el taller.
// El orden de llegada es el orden de atención (FIFO: first in, first out). Nadie se cuela.
//
// Encapsula un Queue<T> en vez de exponerlo: así la cola solo se usa como cola
// (no hay forma de sacar uno del medio) y se añaden las reglas del taller (capacidad, sin duplicados).
public sealed class ColaTaller
{
    private readonly Queue<VehiculoMotorizado> _espera;

    public ColaTaller(int plazasDeEspera)
    {
        PlazasDeEspera = Validar.MayorQueCero(plazasDeEspera, nameof(plazasDeEspera));
        // Capacidad inicial: el array interno ya nace con el tamaño máximo y nunca tendrá que crecer.
        _espera = new Queue<VehiculoMotorizado>(plazasDeEspera);
    }

    public int PlazasDeEspera { get; }

    public int EnEspera => _espera.Count;

    public bool HayCola => _espera.Count > 0;

    // Enqueue: entra por el FINAL.
    public Resultado<int> Llegar(VehiculoMotorizado vehiculo)
    {
        ArgumentNullException.ThrowIfNull(vehiculo);
        if (_espera.Count >= PlazasDeEspera)
        {
            return Resultado<int>.Error($"No caben más vehículos en espera ({PlazasDeEspera}).");
        }

        // Contains recorre la cola entera (O(n)): bien para unas pocas plazas, no para miles.
        if (_espera.Contains(vehiculo))
        {
            return Resultado<int>.Error($"{vehiculo.Marca} {vehiculo.Modelo} ya está en la cola.");
        }

        _espera.Enqueue(vehiculo);
        return _espera.Count;   // posición en la cola (conversión implícita a Resultado<int>, lección 22)
    }

    // TryPeek: mirar quién va primero SIN sacarlo.
    public bool TryVerSiguiente([NotNullWhen(true)] out VehiculoMotorizado? siguiente) => _espera.TryPeek(out siguiente);

    // TryDequeue: sacar al primero. Con Dequeue() a secas, una cola vacía lanzaría InvalidOperationException.
    public bool TryAtenderSiguiente([NotNullWhen(true)] out VehiculoMotorizado? atendido)
    {
        if (!_espera.TryDequeue(out atendido))
        {
            return false;
        }

        atendido.Inspeccionar();
        return true;
    }

    // Copia en orden de llegada (ToArray recorre de la cabeza al final). La cola no cambia.
    public IReadOnlyList<VehiculoMotorizado> VerCola() => _espera.ToArray();
}
