namespace AutoShop.Store;

public interface IInspeccionable
{
    // no se puede instanciar, solo se puede implementar en clases
    // no se indica como se implementa, solo se indica que debe implementarse
    void Inspeccionar();
} 