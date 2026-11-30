using AutoShop.Store; 

decimal velocidadMaxima = 200.0m;
// Upcasting (conversión ascendente) en C#,
Vehiculo vehiculo = (Vehiculo)new Moto("ducati", "A1", velocidadMaxima, 2);

vehiculo.Acelerar();

List<IInspeccionable> vehiculos 
   = new List<IInspeccionable>()
{
    // new Moto("ducati", "A1", velocidadMaxima, 2),
    new Moto(),
    new Coche(),
    new Triciclo()
};

foreach (var vehiculo in vehiculos)
{
    vehiculo.Inspeccionar();
    Console.WriteLine();
}