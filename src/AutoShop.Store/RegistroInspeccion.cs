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

    // int? en lugar del clásico -1: el tipo de retorno ya dice "puede no haber resultado".
    // List<T>.IndexOf devuelve -1 (un "valor mágico" que hay que recordar comprobar);
    // con int? el compilador obliga a tratar el null antes de usarlo como int (CS0266).
    public int? BuscarIndice(string texto)
    {
        for (int i = 0; i < _observaciones.Count; i++)
        {
            if (_observaciones[i].Contains(texto, StringComparison.OrdinalIgnoreCase))
            {
                return i;      // int se convierte solo en int? (conversión implícita)
            }
        }

        return null;           // "no encontrado", sin inventar un número
    }

}
