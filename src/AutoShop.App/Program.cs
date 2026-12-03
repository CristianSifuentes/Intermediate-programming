using AutoShop.Store;

// Crear vehículos
Moto moto = new(
    "Ducati",
    "Panigale V4",
    300m,
    2,
    1103
);

Coche coche = new(
    "BMW",
    "M3",
    250m,
    4,
    "Trasera"
);

Triciclo triciclo = new(
    "Trek",
    "Triciclo Infantil",
    25m,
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
e.Evaluar(true);

// Paso 4: params, reglas de resolución, coste del arreglo
registro.Agregar("A");
registro.Agregar("B", "C", "D");

Vehiculo v2 = coche;


