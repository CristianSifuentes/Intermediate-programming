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

