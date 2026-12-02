namespace AutoShop.Store;

public interface IEvaluable
{
    bool EstaAprobado { get; }
    DateTime FechaEvaluacion { get; }
    string Observaciones { get; }

    void Evaluar(bool aprobado, string observaciones);
}
