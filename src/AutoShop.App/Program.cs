using AutoShop.Store; 

decimal velocidadMaxima = 200.0m;
Vehiculo vehiculo = (Vehiculo)new Moto("ducati", "A1", velocidadMaxima, 2, 1000);

Console.WriteLine($"Vehiculo: {vehiculo.Marca} {vehiculo.Modelo} Velocidad Maxima: {vehiculo.VelovidadMaxima} Ruedas: {vehiculo.NumeroRuedas}");