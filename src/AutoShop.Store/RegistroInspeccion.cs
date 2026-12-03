namespace AutoShop.Store;

public class RegistroInspeccion : IRegistroInspeccion
{
    private readonly List<string> _observaciones = new();

    public string this[int index]
    {
        get => _observaciones[index];
        set => _observaciones[index] = value;
    }

    public int TotalObservaciones => _observaciones.Count;

    public void Agregar(string observacion)
    {
        if (string.IsNullOrWhiteSpace(observacion))
        {
            throw new ArgumentException("La observación no puede estar vacía.", nameof(observacion));
        }
        _observaciones.Add(observacion);
    }

    // Paso 4: params, reglas de resolución, coste del arreglo
    public void Agregar(params string[] observaciones)
    {
        Agregar(string.Join(", ", observaciones));
    }

}
