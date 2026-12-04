using AutoShop.Store;
using AutoShop.Store.Extensions;

namespace AutoShop.Tests;

// Tests añadidos tras mirar el informe de cobertura: estas clases tenían 0 % de líneas probadas.
public class ExtensionesTests
{
    [Theory]
    [InlineData("ducati", "Ducati")]
    [InlineData("", "")]
    [InlineData("a", "A")]
    public void PrimeraMayuscula_PoneEnMayusculaSoloLaPrimeraLetra(string texto, string esperado)
    {
        Assert.Equal(esperado, texto.PrimeraMayuscula());
    }

    [Fact]
    public void PrimeraMayuscula_SobreNull_NoLanza()
    {
        string? nada = null;

        // Es una llamada estática (lección 9): no hay NullReferenceException por llamar "sobre" null.
        Assert.Null(nada!.PrimeraMayuscula());
    }

    [Fact]
    public void MasRapido_DevuelveElDeMayorVelocidadMaxima_ONullSiNoHayNinguno()
    {
        Coche lento = new("Fiat", "Panda", 150m, 4, 70m, "Gasolina", "Delantera");
        Coche rapido = new("Porsche", "911", 300m, 4, 450m, "Gasolina", "Trasera");

        Assert.Same(rapido, new List<Vehiculo> { lento, rapido }.MasRapido());
        Assert.Null(new List<Vehiculo>().MasRapido());
    }

    [Fact]
    public void PropiedadesDeExtension_DeCamion()
    {
        Camion camion = new("Volvo", "FH", 110m, 500m, "Diésel", 20000m, 3);

        camion.Cargar(5000m);

        Assert.Equal(25m, camion.PorcentajeCarga);
        Assert.False(camion.EstaLleno);
    }
}

public class PiezaTests
{
    [Fact]
    public void Cuadrado_AreaYPerimetro()
    {
        IPieza pieza = new Cuadrado(3m);

        Assert.Equal(9m, pieza.Area());
        Assert.Equal(12m, pieza.Perimetro());
    }

    [Fact]
    public void Rectangulo_Describir_UsaElCodigoComunDeLaClaseAbstracta()
    {
        Rectangulo rectangulo = new(4m, 2.5m);

        Assert.Equal("Rectángulo -> Área: 10.0, Perímetro: 13.0", rectangulo.Describir());
    }

    [Fact]
    public void Pieza_ConMedidaNoPositiva_Lanza()
    {
        Assert.Throws<ArgumentOutOfRangeException>(() => new Rectangulo(4m, 0m));
    }
}
