namespace AutoShop.Store;

// Lección 18 · Dependencias detrás de INTERFACES.
// El servicio de inspección necesita leer y guardar vehículos, pero no le importa DÓNDE
// (una base de datos, un fichero, memoria). Depende del contrato, no de la implementación (DIP, lección 4).
// Eso es lo que permite sustituirlo por un mock en los tests.
public interface IRepositorioVehiculos
{
    VehiculoMotorizado? Buscar(string matricula);

    void GuardarInspeccion(string matricula, bool aprobado, DateTimeOffset fecha);
}

// Avisar al dueño (email, SMS...). En un test no queremos mandar emails de verdad.
public interface INotificador
{
    void Enviar(string destinatario, string mensaje);
}
