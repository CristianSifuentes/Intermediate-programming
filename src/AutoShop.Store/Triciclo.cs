namespace AutoShop.Store;
public class Triciclo: Mixto
{
    public string TipoManillar { get; set; } = string.Empty;

    public void AsignarRuedas()
    {
        NumeroRuedas = 4;
    }
}