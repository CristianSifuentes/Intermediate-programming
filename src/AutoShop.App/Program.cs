using AutoShop.Store;

// Crear vehículos
Moto moto = new(
    "Ducati",
    "Panigale V4",
    300m,
    2,
    215m,
    "Gasolina",
    1103
);

Coche coche = new(
    "BMW",
    "M3",
    250m,
    4,
    480m,
    "Gasolina",
    "Trasera"
);

Triciclo triciclo = new(
    "Trek",
    "Triciclo Infantil",
    25m,
    0.5m,
    "Eléctrico",
    "Recto"
);

// Encapsulamiento: controlar la velocidad
moto.VelocidadActual = 150m;

Console.WriteLine($"Velocidad de la moto: {moto.VelocidadActual} km/h");

// Polimorfismo: utilizar la clase base
List<Vehiculo> vehiculos = new()
{
    moto,
    coche,
    triciclo
};

Console.WriteLine("\n--- Aceleración ---");

foreach (Vehiculo vehiculo in vehiculos)
{
    vehiculo.Acelerar();
}

// Interfaces: trabajar con un contrato común
List<IInspeccionable> inspeccionables = new()
{
    moto,
    coche,
    triciclo
};

Console.WriteLine("\n--- Inspecciones ---");

foreach (IInspeccionable elemento in inspeccionables)
{
    elemento.Inspeccionar();
    Console.WriteLine("----------------------");
}

Document documento = new Document();
((IImprimible)documento).Ejecutar();
((IExportable)documento).Ejecutar();

Coche coche2 = new Coche();
coche2.Marca = "Audi";
coche2.Modelo = "A4";
coche2.Traccion = "Delantera";

Console.WriteLine($"\nCoche 2: {coche2.Marca} {coche2.Modelo}, Tracción: {coche2.Traccion}");


// IEvaluable: la evaluación se hace a través de un método, no asignando propiedades
moto.Evaluar(true, "Frenos y luces en buen estado");
Console.WriteLine($"\nMoto aprobada: {moto.EstaAprobado} ({moto.FechaEvaluacion:g}) - {moto.Observaciones}");

// IRegistroInspeccion: acceso por indexador
RegistroInspeccion registro = new();
registro.Agregar("Presión de neumáticos correcta");
registro.Agregar("Aceite por cambiar");
registro[1] = "Aceite cambiado";

Console.WriteLine("\n--- Registro de inspección ---");
for (int i = 0; i < registro.TotalObservaciones; i++)
{
    Console.WriteLine($"{i}: {registro[i]}");
}

// IPieza: una capacidad ajena a la jerarquía Vehiculo
IPieza pieza = new Cuadrado(5m);
Console.WriteLine($"\nCuadrado -> Área: {pieza.Area()}, Perímetro: {pieza.Perimetro()}");


// Paso 1: sobrecarga de métodos (mismo nombre, distintos parámetros)
Console.WriteLine("\n--- Sobrecarga: Suma ---");
Console.WriteLine($"Suma(int, int):       {coche.Suma(2, 3)}");
Console.WriteLine($"Suma(string, string): {coche.Suma("Auto", "Shop")}");


// Paso 2: sobrecarga frente a sobrescritura
// Observa: Acelerar() ejecuta la 
// versión de Moto (dinámico); Acelerar(50m) siempre ejecuta 
// la de Vehiculo (estático, no es virtual).
// Se puede usar un objeto de tipo Vehiculo para referenciar a un objeto de tipo Moto
Vehiculo v1 = moto;
v1.Acelerar();
v1.Acelerar(30m);

IEvaluable e  = moto;
// e.Evaluar(true);   // Paso 3: CS7036, IEvaluable solo conoce Evaluar(bool, string)
moto.Evaluar(true);     // desde Moto sí existe la sobrecarga

// Paso 4: params, reglas de resolución, coste del arreglo
registro.Agregar("A");
registro.Agregar("B", "C", "D");

// Paso 5: la sobrecarga se resuelve por el tipo declarado de la variable
Console.WriteLine("\n--- Paso 5: tipo declarado ---");
Test test = new();
Vehiculo v2 = moto;    // mismo objeto, variable de tipo Vehiculo

test.Revisar(v2);      // "Revisando vehículo": decide el tipo de la variable (Vehiculo)
test.Revisar(moto);    // "Revisando moto": la variable es Moto

// null encaja en Vehiculo y en Moto; el compilador elige Revisar(Moto) por ser más específico.
// Compila, pero lanza NullReferenceException al ejecutarse porque Revisar lee moto.Marca.
// test.Revisar(null!);

// Para ver CS0121: añade Revisar(string texto) en Test.cs y descomenta:
// test.Revisar(null!);            // ❌ CS0121: ambigua entre Revisar(Moto) y Revisar(string)
test.Revisar((string?)null);    // ✅ el cast resuelve la ambigüedad

// Clase abstracta: VehiculoMotorizado define el contrato y el estado común; Camion lo completa
Console.WriteLine("\n--- Clase abstracta: VehiculoMotorizado ---");
// VehiculoMotorizado vm = new VehiculoMotorizado(...);   // ❌ CS0144: no se puede crear una instancia de una clase abstracta

Camion camion = new("Volvo", "FH16", 120m, 750m, "Diésel", 18000m, 3);
camion.Arrancar();                 // implementación obligatoria del método abstracto
camion.Cargar(12000m);
camion.Acelerar();                 // override: decide según la carga
camion.Inspeccionar();

// Polimorfismo con la base abstracta: la variable es abstracta, el objeto es concreto
VehiculoMotorizado motorizado = camion;
motorizado.Apagar();               // método concreto heredado de la clase abstracta
Console.WriteLine($"Motor encendido: {motorizado.MotorEncendido}");

// Paso 1 (abstract): Vehiculo es abstracta; Tipo y DetalleEspecifico los aporta cada derivada
Console.WriteLine("\n--- Vehiculo abstracta: MostrarInformacion ---");
// Vehiculo generico = new Vehiculo();   // ❌ CS0144: Vehiculo es abstracta

List<Vehiculo> flota = new() { moto, coche, triciclo, camion };
foreach (Vehiculo v in flota)
{
    Console.WriteLine(v.MostrarInformacion());   // método concreto de la base que llama a miembros abstractos
}

// Paso 2 (abstract): Pieza es abstracta e implementa IPieza; cada figura sobrescribe Area y Perimetro
Console.WriteLine("\n--- Pieza abstracta ---");
List<Pieza> piezas = new() { new Cuadrado(3m), new Rectangulo(4m, 2.5m) };
foreach (Pieza p in piezas)
{
    Console.WriteLine(p.Describir());   // código común de la clase abstracta
}
// ((Cuadrado)piezas[0]).Lado = -5;     // ❌ CS0200: Lado es de solo lectura
// new Cuadrado(-5m);                    // compila, pero lanza ArgumentOutOfRangeException

// Paso 3 (abstract): toda la flota motorizada hereda de VehiculoMotorizado
Console.WriteLine("\n--- VehiculoMotorizado: Arrancar ---");
List<VehiculoMotorizado> motorizados = new() { moto, coche, triciclo, camion };
foreach (VehiculoMotorizado m in motorizados)
{
    m.Arrancar();   // abstracto en la base: cada vehículo tiene su versión
}
// class CamionArticulado : Camion { public override void Arrancar() { } }   // ❌ CS0239: Arrancar es sealed en Camion
