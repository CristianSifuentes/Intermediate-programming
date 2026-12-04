using System.Numerics;

namespace AutoShop.Store;

// Lección 31 · Un enum [Flags]: un coche puede tener VARIOS extras a la vez, y cada extra es un BIT.
//
//   Equipamiento e = AireAcondicionado | Navegador;   →  0b0000_0011 = 3
//
// Lo que [Flags] NO hace: no convierte los valores en bits. Los valores son los que se escriben;
// por eso se usan potencias de 2 (1 << n). El atributo solo cambia ToString() y Enum.Parse
// para que muestren y lean combinaciones ("AireAcondicionado, Navegador").
//
// ushort (16 bits) como tipo subyacente: caben 16 extras y en la base de datos ocupa 2 bytes.
[Flags]
public enum Equipamiento : ushort
{
    Ninguno = 0,
    AireAcondicionado = 1 << 0,        // 0b0000_0001 =   1
    Navegador = 1 << 1,                // 0b0000_0010 =   2
    SensoresAparcamiento = 1 << 2,     // 0b0000_0100 =   4
    CamaraTrasera = 1 << 3,            // 0b0000_1000 =   8
    AsientosCalefactables = 1 << 4,    // 0b0001_0000 =  16
    TechoSolar = 1 << 5,               // 0b0010_0000 =  32
    ControlCrucero = 1 << 6,           // 0b0100_0000 =  64
    EngancheRemolque = 1 << 7,          // 0b1000_0000 = 128

    // Combinaciones con nombre: no son bits nuevos, son la unión de otros.
    PackConfort = AireAcondicionado | AsientosCalefactables | ControlCrucero,
    PackTecnologia = Navegador | SensoresAparcamiento | CamaraTrasera,
    Todo = PackConfort | PackTecnologia | TechoSolar | EngancheRemolque,
}

public static class EquipamientoExtensions
{
    // "Tiene TODOS estos": los bits pedidos, filtrados con &, siguen siendo los pedidos.
    // Hace lo mismo que HasFlag, pero dice explícitamente que con un pack se exige el pack entero.
    public static bool TieneTodo(this Equipamiento equipamiento, Equipamiento pedidos) =>
        (equipamiento & pedidos) == pedidos;

    // "Tiene ALGUNO de estos": al filtrar queda al menos un bit.
    public static bool TieneAlguno(this Equipamiento equipamiento, Equipamiento pedidos) =>
        (equipamiento & pedidos) != 0;

    // Cuántos extras (bits a 1). PopCount es UNA instrucción del procesador (popcnt / cnt).
    public static int Cantidad(this Equipamiento equipamiento) => BitOperations.PopCount((uint)equipamiento);

    // Solo bits que existen: (Equipamiento)256 compila y no corresponde a ningún extra.
    // Enum.IsDefined no sirve para combinaciones: IsDefined(AireAcondicionado | TechoSolar) es false.
    public static bool EsValido(this Equipamiento equipamiento) => (equipamiento & ~Equipamiento.Todo) == 0;

    // Los extras sueltos (sin los packs), en orden de bit.
    public static IEnumerable<Equipamiento> Extras(this Equipamiento equipamiento) =>
        Enum.GetValues<Equipamiento>().Where(e => BitOperations.IsPow2((uint)e) && equipamiento.HasFlag(e));
}
