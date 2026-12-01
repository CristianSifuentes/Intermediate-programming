namespace AutoShop.Store;

public class Cuadrado : IPieza
{
    public decimal Lado { get; set; }

    public Cuadrado(decimal lado)
    {
        if (lado <= 0)
        {
            throw new ArgumentException("El lado del cuadrado debe ser mayor que cero.");
        }
        Lado = lado;
    }

    public decimal Area()
    {
        return Lado * Lado;
    }

    public decimal Perimetro()
    {
        return 4 * Lado;
    }
}