namespace AutoShop.Store;

public interface IRegistroInspecciona
{
    //Un indexador permite acceder a
    // elementos de un objeto utilizando una sintaxis similar a la de un arreglo.
    string this[int index] { get; set; }
    int  TotalObservaciones { get; }
  
}