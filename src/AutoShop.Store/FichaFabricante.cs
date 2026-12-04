using System.Dynamic;
using System.Globalization;

namespace AutoShop.Store;

// Lección 14 · Un uso LEGÍTIMO de dynamic: datos cuya forma no se conoce al compilar.
//
// Cada fabricante envía la ficha técnica como texto "clave=valor" y cada uno manda campos distintos:
//   Ducati:  "par=124;peso=195;asiento=830"
//   Volvo:   "ejes=3;tara=9200;euro=6"
// No podemos escribir una clase con todas las propiedades posibles. DynamicObject permite que
//   ficha.Peso   se resuelva AL EJECUTAR, buscando "peso" en el diccionario.
//
// Cómo funciona: cuando el código hace ficha.Peso sobre una variable dynamic, el runtime (el
// "binder" de C#, en Microsoft.CSharp) pregunta al objeto si sabe resolver "Peso". Si hereda de
// DynamicObject, llama a TryGetMember; si devuelve false, se lanza RuntimeBinderException.
public sealed class FichaFabricante : DynamicObject
{
    private readonly Dictionary<string, decimal> _datos = new(StringComparer.OrdinalIgnoreCase);

    public FichaFabricante(string texto)
    {
        foreach (string par in texto.Split(';', StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries))
        {
            string[] partes = par.Split('=', 2);
            _datos[partes[0]] = decimal.Parse(partes[1], CultureInfo.InvariantCulture);
        }
    }

    // Acceso con tipos (sin dynamic): siempre disponible y comprobado por el compilador.
    public bool Tiene(string campo) => _datos.ContainsKey(campo);

    public IEnumerable<string> Campos => _datos.Keys;

    // ficha.Peso  →  TryGetMember(binder.Name = "Peso")
    public override bool TryGetMember(GetMemberBinder binder, out object? result)
    {
        bool existe = _datos.TryGetValue(binder.Name, out decimal valor);
        result = existe ? valor : null;
        return existe;   // false → RuntimeBinderException en quien hizo ficha.Xxx
    }

    // Para que el depurador y las herramientas sepan qué "propiedades" tiene.
    public override IEnumerable<string> GetDynamicMemberNames() => _datos.Keys;
}
