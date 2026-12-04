using AutoShop.Store;

namespace AutoShop.App.Lecciones;

// ============================================================================
// Lección 3 del curso · Encapsulamiento
// https://www.netmentor.es/entrada/encapsulamiento-poo
//
// Encapsular = dar a cada miembro el acceso MÍNIMO que necesita, y que el estado de un
// objeto solo cambie por caminos que la propia clase controla (y valida).
// ============================================================================
public static class Leccion03Encapsulamiento
{
    public static void Ejecutar()
    {
        Console.WriteLine("\n=== Lección 3 · Encapsulamiento ===");

        Paso1Velocimetro();
    }

    // Paso 1: lógica oculta detrás de una propiedad (el ejemplo del artículo, corregido).
    private static void Paso1Velocimetro()
    {
        Console.WriteLine("\n--- Paso 1: velocímetro ---");
        Coche coche = new("Seat", "León", 230m, 4, 150m, "Gasolina", "Delantera");

        coche.VelocidadActual = 100m;
        Console.WriteLine($"Velocidad real: {coche.VelocidadActual} km/h · el velocímetro marca: {coche.VelocidadMarcada} km/h");

        // Lo que guardas es lo que lees: VelocidadActual no se "contamina" con el error del velocímetro.
        coche.VelocidadActual += 10m;
        Console.WriteLine($"Tras +10: real {coche.VelocidadActual}, marcada {coche.VelocidadMarcada}");   // 110 / 112

        // El setter de VelocidadActual también encapsula una regla: nunca por encima de la máxima.
        coche.VelocidadActual = 999m;
        Console.WriteLine($"Pido 999 → real {coche.VelocidadActual} (la máxima del coche)");

        // coche.VelocidadMarcada = 50m;              // ❌ CS0200: solo tiene get
        // _ = Vehiculo.ErrorVelocimetro;            // ❌ CS0117: 'Vehiculo' no contiene una definición
        // Ojo: no es CS0122 ("inaccesible") sino CS0117 ("no existe"). Desde OTRO ensamblado el
        // compilador ni siquiera ve los miembros internal: AutoShop.App compila contra el ensamblado
        // de referencia de AutoShop.Store, y para App ese miembro simplemente no está.
    }
}
