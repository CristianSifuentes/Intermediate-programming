namespace AutoShop.Store;

public interface IEvaluable
{
   bool EstaAprobado { get; set;}
   DateTime FechaEvaluacion { get;}
   string Observaciones { get; set;}
}