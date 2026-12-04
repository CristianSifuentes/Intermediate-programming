# Intermediate Programming (C# / .NET)

Módulo de programación intermedia con C# 15 / .NET 11: qué es cada concepto, cómo se escribe y cuándo conviene usarlo. Empieza por la **Programación Orientada a Objetos** (herencia, polimorfismo, encapsulamiento, interfaces…) y sigue con el resto del curso: excepciones, generics, LINQ, tests y dobles de prueba, colecciones (`Queue`, `Stack`, `List`, `Dictionary`, `PriorityQueue`), nulos, `[Flags]`, las novedades de C# 14 (`?.=`, extension members, `field`), constructores primarios y Central Package Management.

Los ejemplos se apoyan en el proyecto `AutoShop`: la jerarquía de vehículos (`Vehiculo`, `VehiculoMotorizado`, `Coche`, `Moto`, `Camion`), sus piezas y clientes (`Pieza`, `Neumatico`, `Cliente`, `Matricula`) y el taller que los gestiona (`ColaTaller`, `OrdenTrabajo`, `TriajeTaller`, `Catalogo`, `Almacen`, `ServicioInspeccion`).

## Cómo ejecutarlo

```bash
dotnet build
dotnet run --project src/AutoShop.App
dotnet test
dotnet msbuild tests/AutoShop.Tests -t:ListarPaquetes
```

- `dotnet run` ejecuta primero las demostraciones de POO de `Program.cs` y después cada lección de la carpeta `Lecciones/` (`Leccion03Encapsulamiento.Ejecutar()`, …, `Leccion36CentralPackageManagement.Ejecutar()`), en el orden del curso.
- `dotnet test` ejecuta las pruebas xUnit de `tests/AutoShop.Tests` (196 pruebas).
- `ListarPaquetes` es un target propio (lección 36) que muestra los paquetes NuGet del proyecto con la versión que les da `Directory.Packages.props`.

Tanto `Program.cs` como cada `LeccionNN*.cs` terminan con **laboratorios de errores**: bloques comentados que, al descomentarlos uno a uno, producen un error de compilación concreto (CS0144, CS0712, CS1106…). Descomenta un caso, ejecuta `dotnet build`, lee el error y vuelve a comentarlo. El proyecto compila con `TreatWarningsAsErrors` y `Nullable` activados, así que las advertencias también son errores.

| Carpeta | Contenido |
|---|---|
| [src/AutoShop.Store/](src/AutoShop.Store/) | Biblioteca de clases: vehículos, piezas, clientes y el taller (`ColaTaller`, `OrdenTrabajo`, `TriajeTaller`, `Catalogo`, `Almacen`) |
| [src/AutoShop.Store/Interfaces/](src/AutoShop.Store/Interfaces/) | Contratos (`IInspeccionable`, `IPieza`…) |
| [src/AutoShop.Store/Extensions/](src/AutoShop.Store/Extensions/) | Métodos de extensión y bloques `extension` de C# 14 |
| [src/AutoShop.Store/Excepciones/](src/AutoShop.Store/Excepciones/) | Excepciones propias (`AutoShopException` y derivadas) |
| [src/AutoShop.Store/Genericos/](src/AutoShop.Store/Genericos/) | Tipos genéricos (`Garaje<T>`, `Resultado<T>`) |
| [src/AutoShop.Store/Colecciones/](src/AutoShop.Store/Colecciones/) | Colecciones propias (`ColaCircular<T>`, un buffer circular) |
| [src/AutoShop.Store/Servicios/](src/AutoShop.Store/Servicios/) | `ServicioInspeccion` y el repositorio de vehículos, pensados para inyectar dependencias y probar con dobles |
| [src/AutoShop.App/](src/AutoShop.App/) | Aplicación de consola: `Program.cs` (POO) |
| [src/AutoShop.App/Lecciones/](src/AutoShop.App/Lecciones/) | Una clase por lección del curso, con su demostración y su laboratorio de errores |
| [tests/AutoShop.Tests/](tests/AutoShop.Tests/) | Pruebas xUnit + Moq; los dobles escritos a mano están en `Dobles/` |
| `Directory.Build.props` / `.targets` / `Directory.Packages.props` | Configuración común de todos los proyectos y versiones centralizadas de NuGet (sección 35) |
| [docs/](docs/) | Guías en PDF (ver [Documentación](#documentación)) |

## Contenido

1. [Herencia](#1-herencia)
2. [Polimorfismo](#2-polimorfismo)
3. [Encapsulamiento](#3-encapsulamiento)
4. [Abstracción](#4-abstracción)
5. [Interfaces](#5-interfaces)
6. [Modificador `sealed`](#6-modificador-sealed)
7. [Sobrecarga de métodos](#7-sobrecarga-de-métodos)
8. [Clases abstractas](#8-clases-abstractas)
9. [`static`](#9-static)
10. [Métodos de extensión](#10-métodos-de-extensión)
11. [Excepciones personalizadas](#11-excepciones-personalizadas)
12. [Operador ternario](#12-operador-ternario)
13. [`dynamic`](#13-dynamic)
14. [Generics](#14-generics)
15. [Indexadores](#15-indexadores)
16. [Tests unitarios](#16-tests-unitarios)
17. [Mocks](#17-mocks)
18. [LINQ](#18-linq)
19. [Expresiones regulares](#19-expresiones-regulares)
20. [Tuplas](#20-tuplas)
21. [Operadores de conversión](#21-operadores-de-conversión-implicit--explicit)
22. [Tipos por valor y por referencia](#22-tipos-por-valor-y-por-referencia)
23. [Comprobar valores nulos](#23-comprobar-valores-nulos)
24. [Colas (`Queue<T>`)](#24-colas-queuet)
25. [Pilas (`Stack<T>`)](#25-pilas-stackt)
26. [Listas (`List<T>`)](#26-listas-listt)
27. [Diccionarios (`Dictionary<TKey, TValue>`)](#27-diccionarios-dictionarytkey-tvalue)
28. [Colas de prioridad (`PriorityQueue<TElement, TPriority>`)](#28-colas-de-prioridad-priorityqueuetelement-tpriority)
29. [Dobles de prueba: stub, fake y mock](#29-dobles-de-prueba-stub-fake-y-mock)
30. [El atributo `[Flags]`](#30-el-atributo-flags)
31. [Asignación condicional nula (`?.=`, C# 14)](#31-asignación-condicional-nula--c-14)
32. [Extension members (C# 14)](#32-extension-members-c-14)
33. [La palabra clave `field` (C# 14)](#33-la-palabra-clave-field-c-14)
34. [Constructores primarios](#34-constructores-primarios)
35. [Central Package Management y ficheros `Directory.*`](#35-central-package-management-y-ficheros-directory)
36. [Documentación](#documentación)

> Numeración: las secciones de este README no siguen la numeración del curso. Desde la sección 11, cada sección es la lección del curso con **un número más** (sección 11 = lección 12, Excepciones; …; sección 35 = lección 36), y su archivo de demostración lleva el número del curso: la sección 35 está en `Leccion36CentralPackageManagement.cs`.

---

## 1. Herencia

La herencia permite **derivar una clase de otra**. La clase hija (derivada) puede usar los métodos y propiedades de la clase padre (base), siempre que su modificador de acceso lo permita.

- En C# una clase solo puede heredar de **una única clase base**.
- Sí puede implementar **varias interfaces** (ver [Interfaces](#5-interfaces)).

```csharp
public class Coche : Vehiculo
{
}
```

### 1.1 Constructores y `base`

Un constructor es un método sin tipo de retorno que se llama igual que la clase.

Si una clase no declara ningún constructor, el compilador genera uno vacío sin parámetros. **En cuanto declaras uno propio, ese constructor por defecto deja de existir.**

Al crear un objeto derivado se ejecutan los dos constructores: primero el de la clase base y luego el de la hija. Si el constructor base pide parámetros, la clase hija debe pasárselos con `: base(...)`:

```csharp
public Coche(string marca, string modelo, decimal velocidadMaxima, int numeroRuedas, string traccion)
    : base(marca, modelo, velocidadMaxima, numeroRuedas)
{
    Traccion = traccion;
}
```

> ⚠️ Error típico: `new Coche()` no compila (CS7036) si `Coche` solo tiene un constructor con parámetros.

### 1.2 Una clase hija también es del tipo de la clase padre

La clase hija no solo hereda miembros, también **hereda el tipo**. Por eso un `Coche` se puede usar donde se espera un `Vehiculo`:

```csharp
Vehiculo vehiculo = new Coche("Audi", "A4", 240m, 4, "Delantera");
```

---

## 2. Polimorfismo

*Polimorfismo* significa "muchas formas": distintas clases responden de manera diferente ante la misma operación o contrato.

### 2.1 Polimorfismo dinámico: `virtual` / `override` / `abstract`

El método que se ejecuta se decide **en tiempo de ejecución**, según el **tipo real del objeto**.

| Palabra clave | Dónde se usa | Qué hace |
|---|---|---|
| `virtual` | Clase base | Permite que las derivadas redefinan el miembro |
| `override` | Clase derivada | Reemplaza la implementación de la base |
| `abstract` | Clase base abstracta | Obliga a las derivadas concretas a implementarlo |

```csharp
public abstract class Vehiculo
{
    public abstract string Tipo { get; }                                  // obligatorio en cada derivada
    public virtual void Acelerar() => Console.WriteLine("Acelerando vehículo...");   // opcional
}

public sealed class Coche : VehiculoMotorizado
{
    public override string Tipo => "Coche";
    public override void Acelerar() => Console.WriteLine("Acelerando automóvil...");
}

Vehiculo v = new Coche(...);
v.Acelerar(); // "Acelerando automóvil..." (versión de Coche)
```

### 2.2 Ocultamiento de miembros: `new`

`new` crea en la clase derivada un miembro **independiente** con el mismo nombre, que **oculta** el de la base. Se resuelve **en tiempo de compilación**, según el **tipo declarado de la variable**.

```csharp
public class Base     { public void Saludar() => Console.WriteLine("Base"); }
public class Derivada : Base { public new void Saludar() => Console.WriteLine("Derivada"); }

Base b = new Derivada();
b.Saludar();               // "Base"
((Derivada)b).Saludar();   // "Derivada"
```

### 2.3 Resumen: `override` vs `new`

| | `virtual` + `override` | `new` |
|---|---|---|
| Tipo de polimorfismo | Real (dinámico) | Ocultamiento (estático) |
| Se resuelve por | Tipo real del objeto | Tipo de la variable |
| Momento | Ejecución | Compilación |

---

## 3. Encapsulamiento

Encapsular es **limitar el acceso** a los miembros de una clase, dejando visible solo lo necesario.

- Las clases son la forma más básica de encapsulamiento: agrupan datos y comportamiento.
- Las propiedades con `get` / `set` permiten controlar cómo se lee y se modifica un valor (validaciones, `private set`, `init`...).

### 3.1 Modificadores de acceso

| Modificador | Accesible desde |
|---|---|
| `public` | Cualquier lugar |
| `private` | Solo la clase o struct que lo contiene |
| `protected` | La propia clase y sus derivadas |
| `internal` | El mismo ensamblado (proyecto) |
| `protected internal` | El mismo ensamblado **o** clases derivadas |
| `private protected` | La propia clase y sus derivadas, **solo dentro del mismo ensamblado** |

Truco: `protected internal` = protected **o** internal (basta una); `private protected` = protected **y** internal (hacen falta las dos).

### 3.2 En el proyecto

Demostración en [Leccion03Encapsulamiento.cs](src/AutoShop.App/Lecciones/Leccion03Encapsulamiento.cs).

| Dónde | Qué muestra |
|---|---|
| `Vehiculo.VelocidadMarcada` | El ejemplo del artículo (el velocímetro marca +2 km/h), corregido: el +2 va en **otra** propiedad de solo lectura. Si va en el `get` de `VelocidadActual`, lo que guardas deja de ser lo que lees (`v += 10` suma 12) |
| `Vehiculo.VelocidadMaxima` | Un invariante protegido en el setter: nunca negativa, y si baja, recorta la velocidad actual |
| `Vehiculo.VelocidadActual` | El setter acota el valor con `Math.Clamp(value, 0, VelocidadMaxima)`. Desde la [sección 33](#33-la-palabra-clave-field-c-14) ambas propiedades guardan su valor con `field`, sin declarar un campo `_velocidadActual` |
| `Vehiculo.Marca` / `Modelo` | `init`: se asignan al crear (`new Coche { Marca = "Audi" }`) y luego no cambian (CS8852) |
| `Vehiculo.NumeroRuedas` | `protected set`: desde fuera solo se lee (CS0272) |
| `RegistroInspeccion.Observaciones` | Colección expuesta como `ReadOnlyCollection`: un `IReadOnlyList` que devuelve la `List` interna se puede "romper" con un cast |
| `Concesionario` | Un miembro por modificador, probado desde una derivada en Store (`ConcesionarioOficial`), otra clase en Store (`Taller`) y una derivada en App (`Franquicia`) |

Sorpresa al compilar desde **otro ensamblado**: un miembro `internal` o `private` da CS1061/CS0103 ("no existe") y no CS0122 ("inaccesible"), porque el ensamblado de referencia ni siquiera lo incluye. Un `protected internal` sí da CS0122.

---

## 4. Abstracción

> No confundir con la palabra clave `abstract` de C#.

La abstracción consiste en **representar el mundo real de forma simplificada**, mostrando solo lo relevante y ocultando los detalles.

**Ejemplo:** para frenar, el conductor solo pisa el freno. Por detrás el coche hace muchas acciones distintas (frenos de disco o de tambor), pero el conductor frena siempre igual. *Pisar el freno* es el nivel de abstracción.

### 4.1 Abstracción vs encapsulamiento

| Abstracción | Encapsulamiento |
|---|---|
| Resuelve el problema en el **diseño** | Resuelve el problema en la **implementación** |
| Muestra solo la información relevante | Oculta los datos y el código para protegerlos |
| Se centra en **qué** hace el objeto | Se centra en **cómo** lo hace |

---

## 5. Interfaces

Una **interfaz** (`interface`) es un **contrato**: define qué miembros debe tener una clase o struct, sin imponer cómo funcionan por dentro. Por convención su nombre empieza por `I` (`IInspeccionable`, `IEvaluable`).

### 5.1 Características

- No se pueden instanciar directamente.
- Una clase puede implementar **varias** interfaces (a diferencia de la herencia de clases).
- Una interfaz puede heredar de una o varias interfaces.
- Favorecen el polimorfismo y reducen el acoplamiento.
- Sus miembros sin implementación son públicos y abstractos por defecto.

### 5.2 Miembros que puede declarar

```csharp
public interface IEjemplo
{
    void Procesar();                          // Método
    int Id { get; }                           // Propiedad
    string this[int indice] { get; set; }     // Indexador
    event EventHandler? OperacionFinalizada;  // Evento
}
```

- **Métodos:** comportamientos comunes sin depender de los detalles internos.
- **Propiedades:** datos que se deben exponer. La implementación puede añadir accesores (p. ej. `private set` si la interfaz solo pide `get`).
- **Indexadores:** acceso por índice, como en un arreglo.
- **Eventos:** notificaciones desacopladas entre componentes.

### 5.3 Implementación

Una clase implementa una interfaz con `:` y debe implementar todos sus miembros (mientras tanto se pueden dejar con `throw new NotImplementedException()`).

```csharp
public class Servicio : IProcesable, INotificable
{
    public event EventHandler? OperacionFinalizada;

    public void Procesar()
    {
        Console.WriteLine("Procesando...");
        OperacionFinalizada?.Invoke(this, EventArgs.Empty);
    }
}
```

### 5.4 Implementación explícita

Útil cuando dos interfaces tienen miembros con el mismo nombre y necesitan comportamientos distintos.

```csharp
public class Document : IImprimible, IExportable
{
    void IImprimible.Ejecutar() => Console.WriteLine("Imprimiendo documento...");
    void IExportable.Ejecutar() => Console.WriteLine("Exportando documento...");
}

Document documento = new();
((IImprimible)documento).Ejecutar();
((IExportable)documento).Ejecutar();
```

### 5.5 Herencia de interfaces

```csharp
public interface IUsuarioSeguro : IAutenticable, IAutorizable
{
    void CerrarSesion();
}
```

Quien implemente `IUsuarioSeguro` debe implementar sus miembros y los heredados.

### 5.6 Implementaciones predeterminadas (C# 8+)

Desde C# 8 una interfaz puede incluir cuerpo en algunos miembros:

```csharp
public interface ILogger
{
    void Registrar(string mensaje) => Console.WriteLine(mensaje);
}
```

Úsalas con criterio para no crear interfaces con demasiadas responsabilidades.

### 5.7 Ventajas y relación con SOLID

- **Desacoplamiento, extensibilidad y testabilidad** (fácil sustituir dependencias por *mocks*).
- **SRP:** contratos con una responsabilidad concreta.
- **OCP:** extender con nuevas implementaciones sin tocar a los consumidores.
- **ISP:** interfaces pequeñas y específicas.
- **DIP:** depender de abstracciones, no de implementaciones.

### 5.8 Buenas prácticas

- Una interfaz representa una **capacidad**, no necesariamente una entidad del dominio.
- No crees una interfaz por cada clase si no hay una necesidad real de abstracción.
- No uses interfaces para reutilizar código: para eso están la herencia y la composición.

### 5.9 Interfaces del proyecto `AutoShop`

Todas viven en [src/AutoShop.Store/Interfaces/](src/AutoShop.Store/Interfaces/), dentro del namespace `AutoShop.Store`.

| Interfaz | Miembros | Concepto que ilustra | Implementada por |
|---|---|---|---|
| `IInspeccionable` | `void Inspeccionar()` | Contrato de comportamiento + polimorfismo por interfaz | `VehiculoMotorizado` (abstracta: deja `Inspeccionar` abstracto); lo heredan `Coche`, `Moto`, `Triciclo`, `Camion` |
| `IEvaluable` | `bool EstaAprobado { get; }`<br>`DateTime FechaEvaluacion { get; }`<br>`string Observaciones { get; }`<br>`void Evaluar(bool aprobado, string observaciones)` | Propiedades de solo lectura en el contrato; la implementación añade `private set` y el estado solo cambia vía `Evaluar` | `Moto` |
| `IImprimible` | `void Ejecutar()` | Implementación explícita | `Document` |
| `IExportable` | `void Ejecutar()` | Implementación explícita (mismo nombre y firma que `IImprimible`) | `Document` |
| `IPieza` | `decimal Area()`<br>`decimal Perimetro()` | Interfaz como capacidad ajena a la jerarquía `Vehiculo` | `Pieza` (abstracta); la heredan `Cuadrado`, `Rectangulo` |
| `IRegistroInspeccion` | `string this[int index] { get; set; }`<br>`int TotalObservaciones { get; }` | Indexadores en interfaces | `RegistroInspeccion` |

#### Mapa de implementaciones

```text
Vehiculo (abstract)
└── VehiculoMotorizado (abstract) : IInspeccionable
    ├── Coche (sealed)
    ├── Moto                      : IEvaluable
    ├── Triciclo
    └── Camion                    (Arrancar es sealed override)

Pieza (abstract)    : IPieza
├── Cuadrado (sealed)
└── Rectangulo (sealed)

Document            : IImprimible, IExportable   (implementación explícita)
RegistroInspeccion  : IRegistroInspeccion
```

#### Uso en `Program.cs`

- `List<IInspeccionable>` agrupa `Moto`, `Coche` y `Triciclo` (clases distintas) y llama a `Inspeccionar()` sin conocer el tipo concreto.
- `Document` solo expone `Ejecutar()` mediante un *cast* a la interfaz: `((IImprimible)documento).Ejecutar()` / `((IExportable)documento).Ejecutar()`. Sin el *cast*, `documento.Ejecutar()` no compila.
- `VehiculoMotorizado` implementa `IInspeccionable` pero deja `Inspeccionar()` como `abstract`: la clase abstracta acepta el contrato y traslada la obligación a sus derivadas.
- `moto.Evaluar(...)` asigna aprobación, observaciones y `FechaEvaluacion` de una sola vez.
- `RegistroInspeccion` se recorre con el indexador (`registro[i]`) hasta `TotalObservaciones`.
- `IPieza pieza = new Cuadrado(5m)` calcula área y perímetro a través del contrato.
- `Moto` implementa además `IEvaluable`: una interfaz puede añadirse en cualquier nivel de la herencia.

#### Notas de diseño

- `IEvaluable` solo expone lectura: nadie puede marcar un vehículo como aprobado sin pasar por `Evaluar`, que además fija `FechaEvaluacion`.
- `Moto` guarda `FechaInspeccion` al inspeccionar, pero `Coche` y `Triciclo` no: el contrato `IInspeccionable` no lo exige, cada implementación decide.

---

## 6. Modificador `sealed`

`sealed` pone límites a la herencia y protege comportamientos concretos.

### 6.1 Clases selladas

Una clase `sealed` **no puede tener clases derivadas**. Sí puede instanciarse, heredar de otra clase e implementar interfaces:

```csharp
public sealed class Coche : Vehiculo, IInspeccionable { ... }

public class Deportivo : Coche { } // ❌ CS0509: no se puede heredar de una clase sellada
```

Como implementa interfaces, una clase sellada **sigue participando en el polimorfismo** basado en interfaces.

### 6.2 `sealed override` en métodos y propiedades

Sobrescribe un miembro y **bloquea futuras sobrescrituras** en las clases que deriven de ella.

```csharp
public class Camion : VehiculoMotorizado
{
    public sealed override void Arrancar() { ... }
}

public class CamionArticulado : Camion
{
    public override void Arrancar() { } // ❌ CS0239: Arrancar está sellado
}
```

Funciona igual con propiedades virtuales. El miembro **sigue siendo polimórfico** respecto a `Vehiculo`: una variable `Vehiculo` que apunta a un `Coche` ejecuta la versión de `Coche`.

### 6.3 `sealed` no es inmutabilidad

| Mecanismo | Qué controla |
|---|---|
| `sealed` | La herencia |
| `readonly` | La reasignación de campos |
| `init` | Que una propiedad solo se asigne al inicializar |

Una clase sellada puede ser totalmente mutable. La inmutabilidad requiere controlar todas las formas de modificar el estado.

### 6.4 En el proyecto

Demostración en [Leccion05Sealed.cs](src/AutoShop.App/Lecciones/Leccion05Sealed.cs).

| Dónde | Qué muestra |
|---|---|
| `Coche`, `Triciclo`, `Cuadrado`, `Rectangulo`, `ConcesionarioOficial`, `ResumenVehiculo` | Clases (y un record) selladas: nadie necesita derivar de ellas |
| `Moto` | Se deja **abierta** a propósito: en la lección de mocks, la librería crea una derivada en ejecución |
| `Camion.Arrancar()` | `sealed override`: en reflexión, `IsVirtual = True` e `IsFinal = True` |
| `Vehiculo.ToString()` | `sealed override` **en la base**: todas las derivadas se imprimen igual; el punto de extensión es `DetalleEspecifico()` |

**Diseña para la herencia o prohíbela:** sellar una clase más tarde rompe a quien ya derive de ella; quitar `sealed` no rompe a nadie. Y con un tipo sellado el JIT puede **desvirtualizar** llamadas (llamada directa o *inline*) y `is Coche` es una comparación de tipo exacto.

| Regla | Error |
|---|---|
| Heredar de una clase `sealed` | CS0509 |
| Sobrescribir un `sealed override` | CS0239 |
| `sealed` sin `override` | CS0238 |
| Miembro `virtual` nuevo en una clase sellada | CS0549 |
| Miembro `protected` nuevo en una clase sellada | CS0628 (aviso, error aquí por `TreatWarningsAsErrors`) |

---

## 7. Sobrecarga de métodos

Varios métodos con el **mismo nombre** y **distintos parámetros** (número, tipo u orden). El tipo de retorno no cuenta. A diferencia de `override`, la sobrecarga se resuelve **en compilación**, según el **tipo declarado** de los argumentos.

```csharp
public class Test
{
    public void Revisar(Vehiculo vehiculo) { ... }
    public void Revisar(Moto moto) { ... }
    public void Revisar(string? texto) { ... }
}

Vehiculo v = moto;
test.Revisar(v);                 // Revisar(Vehiculo): decide el tipo de la VARIABLE, no del objeto
test.Revisar(moto);              // Revisar(Moto)
test.Revisar(null!);             // ❌ CS0121: ambigua entre Revisar(Moto) y Revisar(string)
test.Revisar((string?)null);     // ✅ el cast elige la sobrecarga
```

En el proyecto:

| Dónde | Qué muestra |
|---|---|
| `Vehiculo.Acelerar()` / `Acelerar(decimal)` | Sobrecarga junto a sobrescritura: `Acelerar()` es virtual, `Acelerar(decimal)` no |
| `Moto.Evaluar(bool)` / `Evaluar(bool, string)` | Una sobrecarga que la interfaz `IEvaluable` no conoce (`e.Evaluar(true)` da CS7036) |
| `RegistroInspeccion.Agregar(params string[])` | `params`: cada llamada crea un arreglo |
| `Calculadora.Suma(int, int)` / `Suma(string, string)` | Sobrecarga en una clase estática |

---

## 8. Clases abstractas

Una clase `abstract` representa un **concepto incompleto**: no se puede instanciar (CS0144), pero sí tener estado, constructores (normalmente `protected`) y código. Sus miembros `abstract` no tienen cuerpo y **toda derivada concreta debe implementarlos** (CS0534).

| | Clase abstracta | Interfaz |
|---|---|---|
| Estado (campos) y constructores | Sí | No |
| Herencia | Solo una | Varias |
| Cuándo | Relación "es un" con código común | Capacidad que comparten tipos no relacionados |

En el proyecto:

- **`Vehiculo`**: `abstract string Tipo` y `protected abstract string DetalleEspecifico()`. `MostrarInformacion()` es un **método plantilla**: el formato vive en la base y el detalle lo aporta cada derivada.
- **`VehiculoMotorizado`**: añade potencia, combustible y motor; `abstract void Arrancar()` y un `Apagar()` concreto que todos heredan.
- **`Pieza`**: implementa `IPieza` dejando `Area()` y `Perimetro()` abstractos, y aporta `Describir()` y la validación común.

| Regla | Error |
|---|---|
| `new Vehiculo()` | CS0144 |
| Derivada concreta sin implementar un `abstract` | CS0534 |
| `override` que cambia el acceso (`protected` → `public`) | CS0507 |
| `abstract sealed class` | CS0418 |
| Miembro `abstract` en una clase no abstracta | CS0513 |
| Miembro `abstract` con cuerpo | CS0500 |

---

## 9. `static`

Un miembro `static` pertenece a la **clase**, no a cada objeto: hay una sola copia y se usa con el nombre de la clase. Una **clase estática** no se puede instanciar ni heredar (en IL es `abstract sealed`) y todos sus miembros deben ser estáticos.

**Cuándo usarlo:** si un método no usa nada del objeto (ni campos, ni `this`), es candidato a `static`.

```csharp
public static class Calculadora
{
    public static int Suma(int a, int b) => a + b;
    public static decimal KmhAMph(decimal kmh) => Math.Round(kmh / KmPorMilla, 1);
}

int total = Calculadora.Suma(1, 2);   // sin new
```

En el proyecto:

| Dónde | Qué muestra |
|---|---|
| `Calculadora` | Clase estática. `Suma` estaba en `Coche` como método de instancia, pero no usaba nada del coche |
| `Validar.MayorQueCero` | La "clase Util" bien hecha: una regla repetida en `VehiculoMotorizado`, `Camion` y `Pieza`, ahora en un solo sitio |
| `Vehiculo.TotalCreados` / `Vehiculo.Resumen()` | Campo y método estáticos en una clase **no** estática: un contador compartido por todos los vehículos |
| `Pieza.ValidarMedida` | `protected static`: utilidad solo para las derivadas |

| Regla | Error |
|---|---|
| `new Calculadora()` | CS0712 |
| Variable de tipo estático | CS0723 |
| Miembro de instancia en una clase estática | CS0708 |
| Constructor de instancia en una clase estática | CS0710 |
| Heredar de una clase estática | CS0709 |
| Usar un miembro de instancia desde uno estático | CS0120 |
| Llamar a un miembro estático a través de un objeto | CS0176 |

> Una clase estática **sí** puede tener un **constructor estático** (`static Conversor() { ... }`), que se ejecuta una sola vez antes del primer uso.

---

## 10. Métodos de extensión

Permiten **añadir métodos a un tipo sin modificarlo ni heredar de él**. Son métodos estáticos, en una clase estática no genérica, cuyo primer parámetro lleva `this`. Para el compilador, `"ducati".PrimeraMayuscula()` es exactamente `StringExtensions.PrimeraMayuscula("ducati")`.

```csharp
public static class StringExtensions
{
    public static string PrimeraMayuscula(this string texto) =>
        string.IsNullOrEmpty(texto) ? texto : char.ToUpper(texto[0]) + texto[1..];
}
```

Desde C# 14 existen los **bloques `extension`**, que además permiten **propiedades**:

```csharp
public static class CamionExtensions
{
    extension(Camion camion)
    {
        public decimal PorcentajeCarga => Math.Round(camion.CargaActual / camion.CapacidadCarga * 100, 1);
        public bool EstaLleno => camion.CargaActual == camion.CapacidadCarga;
    }
}
```

En el proyecto ([src/AutoShop.Store/Extensions/](src/AutoShop.Store/Extensions/), namespace `AutoShop.Store.Extensions`):

| Extensión | Extiende | Idea |
|---|---|---|
| `PrimeraMayuscula()` | `string` | Un tipo que no es nuestro |
| `VelocidadMaximaMph()`, `EsDeportivo()` | `Vehiculo` | Nuestra jerarquía, sin tocarla (reutiliza `Calculadora`) |
| `MasRapido()` | `IEnumerable<Vehiculo>` | Así funciona LINQ |
| `InspeccionarTodos()` | `IEnumerable<IInspeccionable>` | Extender una interfaz |
| `PorcentajeCarga`, `EstaLleno` | `Camion` | Propiedades de extensión (C# 14) |

Reglas y sorpresas:

| Caso | Resultado |
|---|---|
| Clase no estática o genérica | CS1106 |
| `this` fuera del primer parámetro | CS1100 |
| Clase de extensiones anidada | CS1109 |
| Falta el `using` del namespace | CS1061 |
| Acceder a miembros `private` | CS0122: una extensión solo ve lo público |
| Mismo nombre que un método de instancia | Compila, pero **gana el de instancia** |
| Llamada sobre `null` | No lanza excepción por sí misma: es una llamada estática |

---

## 11. Excepciones personalizadas

Una excepción propia es una clase que hereda de `Exception`. El **tipo** dice qué pasó (se puede atrapar solo ese error) y las **propiedades** llevan el contexto (no hay que analizar el texto del mensaje).

```csharp
public sealed class CargaExcedidaException : AutoShopException
{
    public decimal KilosSolicitados { get; }
    public decimal Exceso => CargaActual + KilosSolicitados - Capacidad;
    ...
}

try { camion.Cargar(300m); }
catch (CargaExcedidaException ex) when (ex.Exceso <= 500m) { ... }   // filtro de excepción
```

Demostración en [Leccion12Excepciones.cs](src/AutoShop.App/Lecciones/Leccion12Excepciones.cs); excepciones en [src/AutoShop.Store/Excepciones/](src/AutoShop.Store/Excepciones/).

| Dónde | Qué muestra |
|---|---|
| `AutoShopException` | Base abstracta del dominio con los tres constructores recomendados (CA1032) |
| `CargaExcedidaException` | Excepción con datos; `Camion.Cargar` la lanza en vez de `InvalidOperationException` |
| `AlbaranInvalidoException` | Envuelve una `FormatException` en `InnerException` (`Camion.CargarDesdeAlbaran`) |
| `Camion.TryCargar` | Patrón Try: lo esperable se responde con `bool`, no con excepciones (~100 veces más barato) |

Ideas clave:

- Los `catch` van de lo concreto a lo general (al revés: CS0160). No atrapes `Exception` "por si acaso".
- `throw;` conserva la pila; `throw ex;` la reinicia (CA2200, error en este proyecto).
- Crear una excepción no es lanzarla: **nada de efectos (logs, emails) en su constructor**, como hace el artículo. Eso lo hace quien la atrapa.
- `finally` se ejecuta siempre, también con `return`. `using` es un `try/finally` que llama a `Dispose()`.

---

## 12. Operador ternario

`condición ? valorSiTrue : valorSiFalse` es una **expresión**: elige un valor. La condición es `bool`, pero el resultado es del tipo de las ramas (el artículo dice que "devuelve siempre un booleano": no es así).

Demostración en [Leccion13OperadorTernario.cs](src/AutoShop.App/Lecciones/Leccion13OperadorTernario.cs).

| Dónde | Qué muestra |
|---|---|
| `Moto.PermisoNecesario` | Ternario anidado (AM / A1 / A2 / A), una condición por línea; la lección lo compara con un `switch` con patrones |
| `Camion.Acelerar()`, `Moto.EstadoEvaluacion()` | Ternarios simples que ya existían |

- **Asociativo por la derecha** (`a ? b : c ? d : e` ≡ `a ? b : (c ? d : e)`), pero las condiciones se **evalúan de izquierda a derecha** y solo hasta la primera `true`. Gana la primera: el orden importa.
- Solo se evalúa **una** rama (sirve de guarda: `kilos == 0 ? 0 : carga / kilos`).
- Tipo: con `var`, las ramas necesitan un tipo común (`Moto` y `Coche` → CS0173). Desde C# 9 el tipo de destino lo resuelve: `Vehiculo v = b ? moto : coche;`.
- Extras: una rama puede ser `throw` (C# 7) y existe el ternario `ref` (C# 7.2).
- Trampas: `"x" + b ? ... ` (precedencia, CS0029), `$"{b ? 1 : 2}"` sin paréntesis (CS8361), usarlo como instrucción (CS0201) o con métodos `void` (CS8209).

---

## 13. `dynamic`

`dynamic` es `object` con una marca (`[Dynamic]`) que le dice al compilador "no compruebes nada": cada uso (propiedad, método, operador, **sobrecarga**) se resuelve **al ejecutar**. `var`, en cambio, es solo una forma corta de escribir un tipo que el compilador sí comprueba.

Demostración en [Leccion14Dynamic.cs](src/AutoShop.App/Lecciones/Leccion14Dynamic.cs).

| Dónde | Qué muestra |
|---|---|
| `Test.Revisar(dynamic)` | La sobrecarga se elige con el tipo **real** (`Revisar(Moto)`), al revés que en la lección de sobrecarga: despacho múltiple |
| `FichaFabricante : DynamicObject` | Uso legítimo: fichas técnicas con campos que no se conocen al compilar (`TryGetMember`) |
| `ExpandoObject` | Bolsa de propiedades que se crean al asignarlas (por dentro, un `IDictionary<string, object?>`) |
| `Reportes.MarcaDesdeDinamico` | En reflexión el parámetro es `Object` con `[Dynamic]` |

Riesgos: un nombre mal escrito compila y lanza `RuntimeBinderException`; los **métodos de extensión no funcionan** sobre `dynamic` (el binder no ve los `using`); el resultado de una operación `dynamic` también es `dynamic` ("contagio"), así que conviene salir pronto asignando a un tipo. Coste: cada uso es un *CallSite* con caché; la primera llamada usa reflexión.

| Regla | Error |
|---|---|
| `M(object)` y `M(dynamic)` a la vez | CS0111 (misma firma) |
| Lambda como argumento de una llamada dinámica | CS1977 |
| Extensión con un argumento `dynamic` | CS1973 |

---

## 14. Generics

Código con un **hueco para un tipo** (`T`) que se rellena al usarlo. Se escribe una vez y el compilador lo comprueba para cada tipo concreto: sin casts y sin *boxing*.

Demostración en [Leccion15Generics.cs](src/AutoShop.App/Lecciones/Leccion15Generics.cs); tipos en [src/AutoShop.Store/Genericos/](src/AutoShop.Store/Genericos/).

| Dónde | Qué muestra |
|---|---|
| `Resultado<T>` | El `OperationResult<T>` del artículo, inmutable, con `Ok(...)` / `Error(...)`. Su campo `static` es distinto para cada `T` |
| `Garaje<TVehiculo> where TVehiculo : VehiculoMotorizado` | Restricción de clase base: dentro se usa `MotorEncendido` y `Arrancar()`; un `Garaje<Moto>` devuelve `Moto` y no admite un `Coche` (CS1503) |
| `Garaje<T>.Listar<TResultado>` | Método genérico dentro de una clase genérica; `TResultado` lo deduce la lambda |
| `Validar.MayorQueCero<T> where T : INumber<T>` | Matemática genérica (C# 11): el mismo método valida `int` (cilindrada) y `decimal` (potencia) |
| `IGarajeLectura<out TVehiculo>` | Covarianza: un `Garaje<Moto>` se lee como `IGarajeLectura<VehiculoMotorizado>` |

Por dentro: los genéricos de .NET existen al ejecutar (**reificación**): `Garaje<Moto>` y `Garaje<Coche>` son tipos distintos. Para `T` de valor, el JIT genera código especializado; para `T` de referencia comparte una versión (`__Canon`).

| Regla | Error |
|---|---|
| Tipo que no cumple la clase base | CS0311 |
| Operador sobre un `T` sin restricción | CS0019 |
| `new T()` sin `new()` / tipo sin constructor vacío | CS0304 / CS0310 |
| `struct` con un tipo referencia / `class` con un tipo valor | CS0453 / CS0452 |
| `new()` que no es la última restricción | CS0401 |
| `out T` usado como parámetro de entrada | CS1961 |
| `List<Vehiculo> l = new List<Moto>()` | CS0029 (`List<T>` no es covariante) |

---

## 15. Indexadores

Un indexador deja usar un objeto como un array (`objeto[índice]`). Se declara con `this[...]` y tiene `get`/`set` como una propiedad; por dentro **es** una propiedad con parámetros llamada `Item` (`get_Item`, `set_Item`, `[DefaultMember("Item")]`).

Demostración en [Leccion16Indexers.cs](src/AutoShop.App/Lecciones/Leccion16Indexers.cs).

| Dónde | Qué muestra |
|---|---|
| `Parking.this[int planta, int plaza]` | Dos dimensiones sobre un `Vehiculo?[,]`; el `set` valida (no aparcar encima de otro) y traduce de 1..N a 0..N-1 |
| `Parking.this[string codigo]` | Sobrecarga: `parking["P2-05"]` reutiliza el indexador de dos enteros |
| `Parking.this[int planta]` | Solo `get`; devuelve una **copia** de la planta (no se filtra el array interno) |
| `FichaFabricante.this[string]` | La alternativa **tipada** a `dynamic` de la lección anterior (y mejor que el `CsvRow` del artículo, que devuelve `dynamic`) |
| `RegistroInspeccion` | Con `Count` + `this[int]` funciona `registro[^1]`; con `Slice(int, int)`, `registro[1..3]` (soporte implícito de C# 8) |
| `[IndexerName("Plaza")]` | Cambia el nombre `Item`; tiene que ser igual en todas las sobrecargas (CS0668) |

| Regla | Error |
|---|---|
| Indexador `static` | CS0106 |
| Dos indexadores con los mismos parámetros | CS0111 |
| Indexador + propiedad `Item` | CS0102 |
| `[]` sobre un tipo sin indexador | CS0021 |
| Indexador sin parámetros | CS1551 |
| Asignar a un indexador sin `set` | CS0200 |

---

## 16. Tests unitarios

Los tests viven en [tests/AutoShop.Tests/](tests/AutoShop.Tests/) (xUnit). Una clase de tests por clase probada, nombres `Metodo_Escenario_ResultadoEsperado` y estructura **AAA** (Arrange, Act, Assert).

```bash
dotnet test
dotnet test --settings tests/coverage.runsettings     # + cobertura de AutoShop.Store (coverlet)
```

| xUnit | MSTest (el del artículo) |
|---|---|
| `[Fact]` | `[TestMethod]` (+ `[TestClass]` en la clase) |
| `[Theory]` + `[InlineData]` / `[MemberData]` | `[DataTestMethod]` + `[DataRow]` |
| `Assert.Equal(esperado, real)` | `Assert.AreEqual(esperado, real)` |
| `Assert.Throws<T>(() => ...)` | `Assert.ThrowsException<T>(...)` (mejor que `[ExpectedException]`) |

Correcciones al artículo:

- **`Assert.Equals(5, resultado)` no comprueba nada**: es `object.Equals`, devuelve un `bool` que nadie mira. Lo correcto es `Assert.AreEqual` (MSTest) o `Assert.Equal` (xUnit).
- `[ExpectedException]` hace pasar el test aunque la excepción salte en el *Arrange*. `Assert.Throws` mide solo la lambda y devuelve la excepción para comprobar sus datos.
- La cobertura **no es de pago**: `coverlet.collector` ya está en el proyecto de tests. Ahora mismo cubre ~53 % de las líneas de `AutoShop.Store`.

Trampas encontradas al escribirlos:

| Caso | Qué pasa |
|---|---|
| `[InlineData(0.01)]` para un `decimal` | Un atributo no admite `decimal`: llega `0,0100000000000000002…` y el test falla. Usa `TheoryData<decimal, decimal>` + `[MemberData]` |
| `Moto.Evaluar` usa `DateTime.Now` | El test solo puede comprobar un intervalo (`Assert.InRange`). Dependencia oculta del reloj: se arregla en la lección de mocks |
| `Vehiculo.ErrorVelocimetro` es `internal` | Los tests lo ven gracias a `InternalsVisibleTo` (en la App, CS0117) |

---

## 17. Mocks

Un test unitario prueba **una** clase. Si esa clase usa una base de datos, un email o el reloj, esas dependencias se sustituyen por objetos simulados que el test controla. Requisito de diseño: la clase **recibe** sus dependencias (por constructor) y depende de **interfaces** o clases abstractas.

```csharp
Mock<IRepositorioVehiculos> repo = new();
repo.Setup(r => r.Buscar("1234ABC")).Returns(moto);                     // qué devolver
ServicioInspeccion servicio = new(repo.Object, notificador.Object, reloj.Object);
servicio.Inspeccionar("1234ABC", ["Frenos"], email);
repo.Verify(r => r.GuardarInspeccion("1234ABC", false, ahora), Times.Once);   // qué se llamó
```

Tests en [ServicioInspeccionTests.cs](tests/AutoShop.Tests/ServicioInspeccionTests.cs) (Moq 4.21); demostración sin librería en [Leccion18Mock.cs](src/AutoShop.App/Lecciones/Leccion18Mock.cs).

| Dónde | Qué muestra |
|---|---|
| `ServicioInspeccion` | Lógica con tres dependencias: `IRepositorioVehiculos`, `INotificador`, `TimeProvider` |
| `Moto.Reloj` (`TimeProvider`, `init`) | El reloj como dependencia: el test de la lección 17 pasa de `InRange` a una fecha **exacta**, y "pasan 40 días" sin esperar |
| Tests | `Setup/Returns`, `It.IsAny`, `It.Is(...)`, `Verify` + `Times`, `Callback`, `Throws`, `VerifyNoOtherCalls`, `MockBehavior.Strict` |
| `MockDeClasesTests` | Moq crea una derivada en ejecución: miembro `virtual` ✅, no virtual → `NotSupportedException`, clase `sealed` (`Coche`) → `NotSupportedException` |
| `RepositorioQueRecuerda`, `RelojFijo` | Lo que Moq genera, escrito a mano |

Nota: en 2023 Moq 4.20.0 incluyó *SponsorLink* (leía el email de git); se retiró en 4.20.2. Alternativas: NSubstitute, FakeItEasy.

---

## 18. LINQ

LINQ son **métodos de extensión sobre `IEnumerable<T>`** que reciben lambdas. La sintaxis de consulta (`from … where … select`) se traduce a esas mismas llamadas.

Demostración en [Leccion19Linq.cs](src/AutoShop.App/Lecciones/Leccion19Linq.cs); operadores propios en [LinqExtensions.cs](src/AutoShop.Store/Extensions/LinqExtensions.cs).

| Dónde | Qué muestra |
|---|---|
| Paso 1 | Las dos sintaxis dan lo mismo (`SequenceEqual`); `let` en la de consulta |
| Paso 2 | **Ejecución diferida**: definir la consulta no evalúa nada; cada `Count()` la repite entera; ve los cambios de la lista; `ToList()` hace una "foto"; borrar mientras se recorre lanza `InvalidOperationException` |
| Paso 3 | `foreach` por dentro: `GetEnumerator()`, `MoveNext()`, `Current`, `Dispose()` |
| Paso 4 | `First`/`Single`/`…OrDefault`. Corrección al artículo: `Count() == 1` + `First()` recorre dos veces; `Single()` lo hace en una y se para en la segunda coincidencia |
| Paso 5 | `OrderBy` + `ThenBy`, `GroupBy`, `Average`, `MaxBy`, `Any`/`All`, `CountBy` e `Index` (.NET 9), `OfType<T>` |
| `LinqExtensions.Filtro<T>` | El filtro del artículo con `yield return` (máquina de estados) y la validación fuera del iterador para que falle al llamar |
| `LinqExtensions.MasRapidosQue` | Un operador del dominio construido con `Where` + `OrderByDescending` |

| Regla | Error |
|---|---|
| Asignar `Where(...)` a una `List<T>` | CS0266 |
| `from x in` sobre un tipo sin `Select`/`Where` | CS1936 |
| `yield` en un método que devuelve `List<T>` | CS1624 |
| `yield return` dentro de un `try` con `catch` | CS1626 |
| Iterador con parámetros `ref`/`out` | CS1623 |

---

## 19. Expresiones regulares

Un patrón describe la forma de un texto. Métodos principales: `IsMatch`, `Match`, `Matches`, `Replace`, `Split`.

Demostración en [Leccion20Regex.cs](src/AutoShop.App/Lecciones/Leccion20Regex.cs); patrones en [Patrones.cs](src/AutoShop.Store/Patrones.cs); tests en [PatronesTests.cs](tests/AutoShop.Tests/PatronesTests.cs).

| Dónde | Qué muestra |
|---|---|
| `Patrones.Matricula()` | Matrícula española (4 cifras + 3 consonantes) con `[GeneratedRegex]`, anclas `^…\z` y grupos con nombre |
| `ServicioInspeccion.Inspeccionar` | Valida y normaliza la matrícula de entrada (`"1234-bcd"` → `"1234 BCD"`) antes de buscar |
| `Patrones.AnonimizarMatriculas` | `Replace` con `$2` para no guardar matrículas completas en logs |
| `Patrones.CampoFicha()` | Extraer `clave = valor` con espacios y decimales |
| `Patrones.Bastidor()` | VIN: 17 caracteres sin I, O ni Q (clases con rangos `[A-HJ-NPR-Z0-9]`) |

Correcciones y trampas:

- `RegexOptions.Compiled` **no** compila al compilar: genera IL al ejecutar. Lo que se genera al compilar es `[GeneratedRegex]` (.NET 7), que además detecta un patrón roto como error de compilación (SYSLIB1042).
- Sin anclas, `IsMatch` busca en cualquier parte. `$` acepta un `\n` final: para validar, `\z`.
- `\d` acepta cifras de cualquier alfabeto (`١٢٣٤`); para 0-9, `[0-9]`.
- `\d*` encuentra coincidencias vacías en todas las posiciones; normalmente quieres `\d+`.
- Retroceso catastrófico (`(a+)+$`): con entradas de usuario es un ataque (ReDoS). Defensas: `matchTimeout` o `RegexOptions.NonBacktracking`.

---

## 20. Tuplas

`(string Marca, int Anio) moto = ("Derbi", 1980);` es un **`ValueTuple`**: un *struct* con campos mutables `Item1`, `Item2`… Los nombres (`Marca`, `Anio`) solo existen para el compilador. `Tuple<T1, T2>` (.NET 4) es la versión antigua: una clase, inmutable, solo con `Item1`…

Demostración en [Leccion21Tuplas.cs](src/AutoShop.App/Lecciones/Leccion21Tuplas.cs).

| Dónde | Qué muestra |
|---|---|
| `VehiculoExtensions.RangoVelocidades` | Devolver dos valores, `(decimal Minima, decimal Maxima)`, en un solo recorrido |
| `Vehiculo.Deconstruct` (2 y 3 valores) | `var (marca, modelo) = moto;` sobre una clase propia; `_` descarta |
| `Parking.TarifaHora` | `switch` con **patrón de tupla**: `("Eléctrico", _) => 0m`, `(_, 2) => 1m`… |
| `ResumenVehiculo` (record) | `Deconstruct` generado por el compilador |

- `==` compara elemento a elemento y **ignora los nombres**. `(a, b) = (b, a)` intercambia sin variable temporal.
- El artículo dice "máximo 8 elementos": con `(…)` no hay límite práctico; desde el 8.º se anida en `Rest`.
- Los nombres viajan como `[TupleElementNames]` en el método; en ejecución y en JSON se pierden (`{}`, o `Item1`/`Item2` con `IncludeFields`). Para datos que salen del programa, mejor un `record`.

| Regla | Error |
|---|---|
| Tupla de un elemento | CS8124 |
| Distinto número de elementos | CS0029 |
| Deconstruir en más variables | CS8132 |
| Nombres distintos a los del destino | CS8123 (aviso, error aquí) |
| Asignar a `Item1` de un `Tuple<…>` | CS0200 |

---

## 21. Operadores de conversión (`implicit` / `explicit`)

Un operador de conversión es un método estático (`op_Implicit` / `op_Explicit`) que el compilador llama por ti al convertir.

- `implicit`: solo si la conversión **nunca falla y no pierde información** (como `int → long`).
- `explicit`: si puede fallar o perder información; obliga a escribir el *cast* (como `long → int`).

Demostración en [Leccion22OperadorImplicito.cs](src/AutoShop.App/Lecciones/Leccion22OperadorImplicito.cs).

| Dónde | Qué muestra |
|---|---|
| `Resultado<T>` ← `T` (`implicit`) | El ejemplo del artículo: `Garaje.Aparcar` hace `return vehiculo;` en vez de `Ok(vehiculo)`. Una conversión estándar puede ir antes: `Resultado<decimal> r = 5;` |
| `Matricula` → `string` (`implicit`) | Objeto de valor (`readonly record struct`): se usa donde se pide un `string` sin escribir nada |
| `Matricula` ← `string` (`explicit`) | `(Matricula)"hola"` lanza `FormatException`; para entradas de usuario, `TryParse` (`IParsable<T>`) |
| `ServicioInspeccion` | Valida la entrada con `Matricula.TryParse` y luego pasa la `Matricula` a métodos que piden `string` |

Límites: no hay conversiones propias desde/hacia interfaces (CS0552, y CS0029 al usarlas con `T` = interfaz); un `struct` siempre admite `default`, que se salta la validación; y una conversión implícita es invisible al leer, así que solo para tipos pequeños y obvios.

| Regla | Error |
|---|---|
| Usar una conversión `explicit` sin *cast* | CS0266 |
| Conversión que no es desde/hacia el tipo que la declara | CS0556 |
| `implicit` y `explicit` para los mismos tipos | CS0557 |
| Operador no `public static` | CS0558 |
| Conversión hacia una interfaz | CS0552 |

---

## 22. Tipos por valor y por referencia

- **Valor** (`struct`, `record struct`, `int`, `decimal`, `enum`…): la variable **contiene** los datos; asignar **copia** los datos.
- **Referencia** (`class`, `record`, `string`, arrays…): la variable contiene la **dirección** de un objeto del heap; asignar copia la dirección y las dos variables **comparten** el objeto.

Demostración en [Leccion23ValorYReferencia.cs](src/AutoShop.App/Lecciones/Leccion23ValorYReferencia.cs).

| Dónde | Qué muestra |
|---|---|
| `Neumatico` (`readonly record struct`) | Tipo por valor del dominio: pequeño, inmutable, sin identidad. `Inflado()` devuelve uno nuevo con `with` |
| `Coche._neumaticos` | Un array de structs dentro de una clase: los 4 valores viven **en el heap**, dentro del array. Leer un elemento da una copia |
| `Coche.Neumaticos` | `AsReadOnly()`: devolver el array como `IReadOnlyList` dejaría escribir con un *cast* (es la misma referencia) |
| Paso 2 | Por defecto se pasa una copia de la variable: con una clase, la copia de la referencia (se puede cambiar el objeto, no reasignar la variable de fuera). `ref`, `in`, `out` |
| Paso 4 | Structs mutables: CS1612 con `lista[0].X = …`, y copias silenciosas en `foreach` y al leer de una lista |
| Paso 6 | 10.000 puntos de dos `int`: unos 320 KB como clase y 80 KB como struct |

Correcciones al artículo:

- Un struct **no** vive siempre en el stack: vive donde vive lo que lo contiene (campo de clase o elemento de array → heap).
- La pauta es unos **16 bytes** (no 16 KB), y es una recomendación, no un límite. `Neumatico` mide 24 bytes.
- Lo que tiene que sobrevivir a la función va en el **heap**, no en el stack (el artículo lo dice al revés).
- `record` también puede ser de valor: `record struct` (C# 10).

| Regla | Error |
|---|---|
| Modificar un miembro de la copia devuelta (`lista[0].Presion = …`) | CS1612 |
| Asignar una propiedad de un `readonly record struct` | CS8852 |
| Un struct que hereda de otro struct | CS0527 |
| Asignar `null` a un struct sin `?` | CS0037 |
| Asignar a un parámetro `in` | CS8331 |
| Salir sin asignar un parámetro `out` | CS0177 |
| `ReferenceEquals` con un tipo de valor | CA2013 |

---

## 23. Comprobar valores nulos

| Versión | Forma | Ojo |
|---|---|---|
| C# 6 | `x == null`, `x != null` | Si el tipo sobrescribe `==`, se **llama a su operador** |
| C# 7 | `x is null`, `x ?? valor`, `x ?? throw …` | `is null` nunca llama a ningún operador |
| C# 8 | `x is { }` | Patrón de propiedades: también `x is { Propietario.Email: { } email }` |
| C# 9 | `x is not null` | La forma clara |

Demostración en [Leccion24ComprobarNulos.cs](src/AutoShop.App/Lecciones/Leccion24ComprobarNulos.cs).

| Dónde | Qué muestra |
|---|---|
| `Cliente` | `==` sobrescrito (igualdad por NIF) bien hecho: dentro usa `is null`; con `== null` se llamaría a sí mismo (desbordamiento de pila) |
| `VehiculoMotorizado.Propietario` | `Cliente?`: referencia que puede ser null; obliga a usar `?.`, `??` o `is not null` |
| `ServicioInspeccion` | Rechaza dependencias null al construirse (hoy con `?? throw new ArgumentNullException(…)` en los inicializadores del constructor primario, ver [sección 34](#34-constructores-primarios)) y usa `ArgumentException.ThrowIfNullOrWhiteSpace` para el email |
| `RepositorioVehiculosExtensions.TryBuscar` | `[NotNullWhen(true)]`: dentro del `if` el compilador sabe que el vehículo no es null |
| Paso 2 | Un `==` descuidado lanza `NullReferenceException` al hacer `x == null`; `x is null` no |

Correcciones al artículo: `int i = null` no compila (CS0037); la sintaxis `parametro!!` se retiró antes de C# 11, y lo que existe es `ArgumentNullException.ThrowIfNull(parametro)`; y con `<Nullable>enable</Nullable>` (activado en este proyecto) el compilador ya sigue cada variable, aunque solo al compilar: `null!` lo engaña.

| Regla | Error |
|---|---|
| `int i = null` | CS0037 |
| Usar un miembro de algo que puede ser null | CS8602 |
| Guardar un posible null en una variable sin `?` | CS8600 |
| Pasar `null` a un parámetro sin `?` | CS8625 |
| `==` sin `!=` | CS0216 |
| Comparar con null un struct (siempre false) | CS8073 |
| `string texto!!` | CS1003 |

---

## 24. Colas (`Queue<T>`)

FIFO: el primero que entra es el primero que sale. `Enqueue` (al final), `Dequeue` (saca el primero), `Peek` (mira el primero sin sacarlo), todas O(1). `TryDequeue`/`TryPeek` evitan la `InvalidOperationException` con la cola vacía.

Demostración en [Leccion25Colas.cs](src/AutoShop.App/Lecciones/Leccion25Colas.cs).

| Dónde | Qué muestra |
|---|---|
| `ColaTaller` | Vehículos esperando turno: encapsula un `Queue<VehiculoMotorizado>` con capacidad y sin duplicados; se vacía con `while (TryAtenderSiguiente(out …))` |
| `Colecciones/ColaCircular<T>` | El ejercicio de entrevista del artículo: `Dequeue` sobre un array. Buffer circular con cabeza y final que dan la vuelta, crecimiento al doble y detección de cambios durante el `foreach` |
| Paso 2 | `foreach` no saca nada; sacar dentro del `foreach` lanza "Collection was modified"; `Peek` devuelve el mismo objeto |
| Paso 4 | Sacar 100.000 del principio: `List.RemoveAt(0)` es O(n) cada vez (cientos de ms) y `Queue.Dequeue` es O(1) (menos de 1 ms) |
| Paso 5 | `Queue<T>` con varios hilos se corrompe; `ConcurrentQueue<T>` no. Para productor/consumidor, `Channel<T>` |

| Regla | Error |
|---|---|
| `cola[0]` (no hay indexador) | CS0021 |
| `cola.Add(…)` (es `Enqueue`) | CS1061 |
| `cola.Dequeue("Opel")` (no se elige cuál sale) | CS1501 |

---

## 25. Pilas (`Stack<T>`)

LIFO: el último que entra es el primero que sale. `Push` (arriba), `Pop` (saca el de arriba), `Peek` (lo mira), todas O(1); `TryPop`/`TryPeek` sin excepción.

Demostración en [Leccion26Stack.cs](src/AutoShop.App/Lecciones/Leccion26Stack.cs).

| Dónde | Qué muestra |
|---|---|
| `OrdenTrabajo` | Deshacer y rehacer con dos pilas de cambios (`Cambio`, un `readonly record struct` privado). Deshacer un "quitar" devuelve la tarea a su posición; un cambio nuevo vacía la pila de rehacer |
| Paso 2 | `foreach` recorre de la cima al fondo; `new Stack<T>(pila)` deja la copia **invertida** |
| Paso 3 | Almacén de neumáticos: una pila vende siempre el lote más nuevo y deja envejecer el fondo; una cola rota bien el stock |
| Paso 4 | La pila de llamadas y `StackOverflowException`; recorrer la jerarquía de `Vehiculo` con un `Stack<T>` en lugar de recursión |

El `Stack` no genérico guarda `object`: mete cada valor en una caja y obliga a hacer *cast* (CS0266). Siempre `Stack<T>`.

| Regla | Error |
|---|---|
| `pila[0]` (no hay indexador) | CS0021 |
| `Push()` sin elemento | CS7036 |
| `int x = pilaNoGenerica.Pop()` | CS0266 |

---

## 26. Listas (`List<T>`)

Un array que crece solo. Índice O(1), `Add` al final O(1) amortizado, `Insert`/`RemoveAt` en medio O(n), `Contains`/`Find` O(n) y `BinarySearch` O(log n) si está ordenada.

Demostración en [Leccion27Listas.cs](src/AutoShop.App/Lecciones/Leccion27Listas.cs).

| Dónde | Qué muestra |
|---|---|
| `Catalogo` | `List<Oferta>` siempre ordenada por precio: `BinarySearch` (y `~` para la posición de inserción) + `Insert`; `RemoveAll(predicado)`, `GetRange`, `Find` |
| `ComparadorPorPrecio` | `IComparer<T>`: la interfaz que usan `Sort` y `BinarySearch` |
| Paso 2 | `Count` frente a `Capacity`: crece 4 → 8 → 16…; 100.000 `Add` reservan unos 1 MB sin capacidad inicial y 400 KB con `new(cantidad)` |
| Paso 3 | `IList<T>` no es de solo lectura; `IReadOnlyList<T>` se recupera con un *cast*; `AsReadOnly()` sí protege (pero es una vista, no una copia) |
| Paso 4 | Borrar recorriendo: `foreach` lanza, un `for` hacia delante se salta elementos, `RemoveAll` es lo correcto |
| Paso 5 | `List.Sort` no es estable (cambia el orden de los iguales); `OrderBy` sí |
| Paso 6 | `SortedList<TKey, TValue>` es un diccionario ordenado (no admite claves repetidas) |

Correcciones al artículo: convertirla a `IList<T>` no la hace inmutable, `RemoveAll` necesita un predicado (vaciar es `Clear`) y desde otra colección lo habitual es `.ToList()`.

| Regla | Error |
|---|---|
| `Add` en un `IReadOnlyList<T>` | CS1061 |
| Asignar con el indexador de un `IReadOnlyList<T>` | CS0200 |
| `RemoveAll()` sin predicado | CS7036 |
| `BinarySearch` con un comparador de otro tipo | CS1503 |

---

## 27. Diccionarios (`Dictionary<TKey, TValue>`)

Pares clave → valor con claves únicas. Por dentro, una tabla hash: `GetHashCode()` elige un cubo y `Equals` compara solo dentro de él, así que buscar, añadir y quitar son O(1) de media.

Demostración en [Leccion28Diccionarios.cs](src/AutoShop.App/Lecciones/Leccion28Diccionarios.cs).

| Dónde | Qué muestra |
|---|---|
| `Almacen` | Stock de recambios: `StringComparer.OrdinalIgnoreCase`, `TryGetValue` (una búsqueda), `GetValueOrDefault`, `Remove` al llegar a 0, `AsReadOnly()` y `CollectionsMarshal.GetValueRefOrAddDefault` para sumar en una sola búsqueda |
| `RepositorioVehiculosEnMemoria` | Ahora usa `Dictionary<Matricula, …>`. Arregla un fallo real: con clave `string`, `Buscar("1234bcd")` no encontraba el `"1234 BCD"` registrado |
| Paso 2 | Leer una clave que no existe lanza `KeyNotFoundException`; escribirla la añade; `TryAdd`, `Remove(clave, out valor)`; el orden no está garantizado |
| Paso 3 | `Cliente` como clave (igualdad por NIF); una clave mutable cambiada deja la entrada perdida |
| Paso 4 | Un `GetHashCode` constante convierte el diccionario en una lista: cientos de ms frente a 1 ms |
| Paso 5 | `ToDictionary` con claves repetidas lanza; `GroupBy` + `ToDictionary`; `FrozenDictionary` para tablas fijas |

Correcciones al artículo: `Remove` de una clave que no existe no lanza (devuelve `false`); para actualizar no hace falta `ContainsKey` (el indexador añade o sustituye); y `ElementAt` es LINQ (O(n)) sobre un orden que `Dictionary` no garantiza.

| Regla | Error |
|---|---|
| `foreach (string k in diccionario)` (son pares) | CS0030 |
| Escribir en un `IReadOnlyDictionary` | CS0200 |
| `Add` sin valor | CS7036 |
| Clave de otro tipo sin conversión implícita | CS1503 |

---

## 28. Colas de prioridad (`PriorityQueue<TElement, TPriority>`)

Sale primero el de **menor** prioridad, no el primero que llegó. Por dentro es un montículo (heap) en un array: `Enqueue` y `Dequeue` O(log n), `Peek` O(1).

Demostración en [Leccion29PriorityQueue.cs](src/AutoShop.App/Lecciones/Leccion29PriorityQueue.cs).

| Dónde | Qué muestra |
|---|---|
| `TriajeTaller` + `Urgencia` | Urgencias del taller. La prioridad es la tupla `(Urgencia, Turno)` para que, con la misma urgencia, se respete la llegada. `Reclasificar` usa `Remove` (.NET 9) y conserva el turno |
| Paso 1 | `EnqueueDequeue`: si lo que entra es lo más urgente, sale él mismo sin llegar a entrar |
| Paso 2 | Con prioridades iguales el orden de salida no está definido (8 coches salen `A H G F E D C B`) |
| Paso 3 | `UnorderedItems` enseña el array del montículo (cuaternario en .NET), que no está ordenado |
| Paso 4 | De mayor a menor con un comparador invertido; los 3 más rápidos de 10.000 con un montículo de 3 (`DequeueEnqueue`) |

Correcciones al artículo: con la misma prioridad **no** salen en orden inverso (no hay orden); `Dequeue` devuelve el de menor prioridad, no "el último"; y desde .NET 9 existe `Remove`, no solo `Clear`.

| Regla | Error |
|---|---|
| `Enqueue` sin prioridad | CS7036 |
| Prioridad de otro tipo | CS1503 |
| `cola[0]` | CS0021 |
| `foreach` sobre la cola (no es `IEnumerable`) | CS1579 |

---

## 29. Dobles de prueba: stub, fake y mock

Un doble sustituye a una dependencia real en una prueba. Los cinco tipos de Gerard Meszaros:

| Tipo | Qué hace | En el proyecto |
|---|---|---|
| Dummy | Se pasa porque hace falta; no debe usarse | `NotificadorDummy` (lanza si se usa) |
| Stub | Respuestas fijas | `RepositorioStub` |
| Spy | Stub que apunta lo que le hicieron | `NotificadorEspia` |
| Mock | Expectativas sobre las llamadas (`Verify`) | `Mock<INotificador>` en Moq |
| Fake | Implementación real pero simplificada | `RelojFalso` (`TimeProvider`), `RepositorioVehiculosEnMemoria` |

Los dobles escritos a mano están en [tests/AutoShop.Tests/Dobles/Dobles.cs](tests/AutoShop.Tests/Dobles/Dobles.cs), y [DoblesDePruebaTests.cs](tests/AutoShop.Tests/DoblesDePruebaTests.cs) prueba el mismo comportamiento con cada uno. Demostración en [Leccion30DoblesDePrueba.cs](src/AutoShop.App/Lecciones/Leccion30DoblesDePrueba.cs).

- Stub, spy y fake verifican el **estado** final; un mock verifica el **comportamiento** (las llamadas), lo que ata el test a la implementación.
- Un `Mock<T>` de Moq con solo `Setup`/`Returns` es en realidad un stub.
- Cuanto más simple el doble, menos detecta: el stub "encuentra" cualquier matrícula; el fake detecta si la normalización falla.
- Un fake no es solo para tests: `RepositorioVehiculosEnMemoria` lo usa la consola.

| Regla | Error |
|---|---|
| Doble que no implementa todos los miembros de la interfaz | CS0535 |
| Miembro con otro tipo de retorno | CS0738 |
| `override` de un método que no existe en la base | CS0115 |

---

## 30. El atributo `[Flags]`

Un enum de bits guarda varias opciones a la vez, una por bit. Combinar `a | b`, quitar `x & ~b`, alternar `x ^ b`, comprobar `(x & b) == b` (o `HasFlag`) y "alguno" `(x & m) != 0`.

Demostración en [Leccion31Flags.cs](src/AutoShop.App/Lecciones/Leccion31Flags.cs).

| Dónde | Qué muestra |
|---|---|
| `Equipamiento` (`[Flags] enum : ushort`) | Extras del coche como potencias de 2 (`1 << n`), con packs que son uniones de bits |
| `Coche.Equipar` / `Desmontar` | `\|=` para añadir y `&= ~` para quitar; rechaza bits que no existen |
| `EquipamientoExtensions` | `TieneTodo` frente a `TieneAlguno`, `Cantidad` con `BitOperations.PopCount`, `EsValido` (propiedades desde la sección 32) |
| Paso 3 | Lo único que cambia el atributo: `ToString` ("Navegador, TechoSolar") y `Enum.Parse` |
| Paso 4 | `HasFlag(Ninguno)` siempre es `true`; `==` no sirve para "tiene"; `(Equipamiento)300` compila; `IsDefined` falla con combinaciones |

Corrección importante al artículo: en `ThirdValue = 10` el 10 es **diez** en decimal, no binario. `[Flags]` no convierte nada en bits; en binario se escribe `0b10`.

| Regla | Error |
|---|---|
| `Equipamiento e = 3;` (solo el 0 es implícito) | CS0266 |
| `a && b` entre enums | CS0019 |
| Valor que no cabe en el tipo subyacente | CS0031 |
| `\|` entre dos enums distintos | CS0019 |

---

## 31. Asignación condicional nula (`?.=`, C# 14)

Hasta C# 13, `?.` y `?[]` solo servían para leer. Desde C# 14 también para escribir: `cliente?.Email = "…"` equivale a `if (cliente is not null) cliente.Email = "…";`. Funciona con `=`, con las asignaciones compuestas (`+=`, `??=`…) y con indexadores; no con `++`/`--`.

Demostración en [Leccion32AsignacionCondicionalNula.cs](src/AutoShop.App/Lecciones/Leccion32AsignacionCondicionalNula.cs).

| Dónde | Qué muestra |
|---|---|
| `ServicioInspeccion` | `vehiculo.Propietario?.Email ??= emailDueno;` y `vehiculo.Propietario?.AvisosRecibidos += 1;` (un vehículo puede no tener dueño) |
| Paso 2 | Si la izquierda es null, la parte derecha **ni se evalúa** (una llamada a un método no ocurre) |
| Paso 3 | `diccionario?["PF-123"] = 10` y `+= 5`; el valor de la expresión es lo asignado o `null` |
| Paso 4 | Escribir `x?.` hace que el análisis de nulos considere que `x` puede ser null a partir de ahí |

El artículo es de la época de la preview; hoy es estable y no hace falta `<LangVersion>preview</LangVersion>`.

| Regla | Error |
|---|---|
| `cliente?.Avisos++` | CS1059 |
| Usar `x.Miembro` después de `x?.Miembro = …` | CS8602 |
| Asignar a una llamada (`coche?.Metodo() = …`) | CS0131 |

---

## 32. Extension members (C# 14)

Antes solo había **métodos** de extensión (`this` en el primer parámetro). C# 14 añade el bloque `extension(Receptor nombre) { … }`, dentro de una clase `static`, que admite métodos, **propiedades**, miembros **estáticos** (`Tipo.Miembro`) y **operadores**.

Demostración en [Leccion33ExtensionMembers.cs](src/AutoShop.App/Lecciones/Leccion33ExtensionMembers.cs).

| Dónde | Qué muestra |
|---|---|
| `EquipamientoExtensions` | Migrado al bloque: `Cantidad`, `EsValido` y `Extras` pasan a ser propiedades; `Equipamiento.ExtrasDisponibles` es estático (un enum con "miembros"); `operator +` une extras |
| `Extensions/FlotaExtensions` | Bloques genéricos con restricción: `EstaVacia`, `VelocidadMaximaMedia`, `PotenciaTotal`, `DeLaMarca` (devuelve `IEnumerable<TVehiculo>`, sin *cast*) |
| Paso 4 | Por dentro son métodos estáticos (`get_Cantidad(Equipamiento)`, `op_Addition`…), así que `EquipamientoExtensions.TieneTodo(e, pack)` sigue funcionando. Un operador de extensión nunca gana a uno existente: `E - E` usa la resta predefinida (`1 - 32` da `65505`) |
| `VehiculoExtensions` | Se queda con la sintaxis antigua a propósito: migrarla obligaría a cambiar todas las llamadas de lecciones anteriores |

| Regla | Error |
|---|---|
| El receptor no cumple la restricción del bloque genérico | CS0311 |
| Llamar con `()` a lo que ahora es una propiedad de extensión | CS1061 |
| Usar un miembro estático de extensión desde un valor | CS0176 |
| Propiedad automática o campo dentro de un bloque `extension` | CS9282 |
| Bloque `extension` en una clase no `static` | CS9283 |

---

## 33. La palabra clave `field` (C# 14)

Para poner lógica en un `get` o un `set` ya no hace falta declarar el campo a mano: `field` es el campo que el compilador crea para esa propiedad, y solo existe dentro de sus accesores. Se puede mezclar un accesor automático con otro con cuerpo: `{ get; set => field = Validar(value); }`.

Demostración en [Leccion34FieldKeyword.cs](src/AutoShop.App/Lecciones/Leccion34FieldKeyword.cs).

| Dónde | Qué muestra |
|---|---|
| `Moto.Cilindrada` | **Arregla un fallo**: era `{ get; set; }` y solo validaba el constructor, así que `moto.Cilindrada = 0` funcionaba. Ahora valida el setter |
| `Vehiculo.VelocidadMaxima` / `VelocidadActual` | Sin `_velocidadMaxima` ni `_velocidadActual`. Como el campo de una propiedad no se ve desde otra, la regla "la actual no supera la máxima" pasa por el setter (`Math.Clamp`) |
| `Coche.Neumaticos` | Inicialización perezosa: `=> field ??= _neumaticos.AsReadOnly();` |
| Paso 3 | Por dentro el campo se llama `<Cilindrada>k__BackingField`, igual que en una propiedad automática |
| Paso 4 | Un inicializador (`= -3`) escribe directo en el campo y **no** pasa por el setter; un miembro antiguo llamado `field` necesita `@field` o `this.field` (CS9258) |

| Regla | Error |
|---|---|
| `field` fuera de los accesores | CS0103 |
| Asignar una propiedad con solo `get` | CS0200 |
| Miembro llamado `field` usado en un accesor | CS9258 |

---

## 34. Constructores primarios

Desde C# 12 cualquier clase o struct puede declarar los parámetros del constructor junto a su nombre: `class ServicioInspeccion(IRepositorioVehiculos repositorio, …)`. Los parámetros se pueden usar en toda la clase.

Demostración en [Leccion35PrimaryConstructors.cs](src/AutoShop.App/Lecciones/Leccion35PrimaryConstructors.cs).

| Dónde | Qué muestra |
|---|---|
| `ServicioInspeccion` | Cada dependencia inicializa un campo `private readonly _x = x ?? throw …`: sigue siendo readonly, sigue validando y mantiene la convención `_nombre` (la duda de nombres del artículo) |
| `OrdenTrabajo` | `public VehiculoMotorizado Vehiculo { get; } = vehiculo ?? throw …` |
| `ColaTaller` | Inicializadores que validan, ejecutados en el orden en que están escritos |
| `RepositorioStub` (tests) | El parámetro se usa en un método: el compilador lo guarda en un campo oculto |
| Paso 2 | Con reflexión: `ServicioInspeccion` solo tiene sus tres campos readonly; `PiezaClase` tiene `<referencia>P` y `<precio>P`, **sin** readonly |
| Paso 3 | Ese campo oculto es mutable: un método puede reasignar el parámetro |

Correcciones al artículo: en una clase los parámetros **no** son "propiedades privadas", son parámetros (y como mucho un campo oculto mutable); y `record ItemDto(int Id, …)` genera `int Id { get; init; }` además de constructor, `Deconstruct` e igualdad.

| Regla | Error |
|---|---|
| Leer un parámetro primario desde fuera | CS1061 |
| Otro constructor sin `: this(...)` | CS8862 |
| Parámetro que inicializa un miembro y además se captura | CS9124 |
| Un inicializador que lee otra propiedad de instancia | CS0236 |

---

## 35. Central Package Management y ficheros `Directory.*`

Tres ficheros en la raíz que MSBuild y NuGet aplican a todos los proyectos de debajo:

| Fichero | Para qué | Cuándo se importa |
|---|---|---|
| [Directory.Build.props](Directory.Build.props) | Propiedades comunes: `net11.0`, `Nullable`, `TreatWarningsAsErrors`… | Antes del `.csproj` |
| [Directory.Packages.props](Directory.Packages.props) | **Versiones** de los paquetes NuGet (`PackageVersion`); los `.csproj` solo dicen `<PackageReference Include="Moq" />` | Con los `.props` |
| [Directory.Build.targets](Directory.Build.targets) | Lo que necesita ver el proyecto ya terminado: metadatos de compilación y el target `ListarPaquetes` | Después del `.csproj` |

```bash
dotnet msbuild tests/AutoShop.Tests -t:ListarPaquetes
```

Demostración en [Leccion36CentralPackageManagement.cs](src/AutoShop.App/Lecciones/Leccion36CentralPackageManagement.cs): lee con reflexión los `[assembly: AssemblyMetadata]` que añade `Directory.Build.targets` (configuración, `Nullable`, `LangVersion`, paquetes centrales) para comprobar que la configuración común llega a los dos ensamblados sin repetirla en sus `.csproj`.

También se activa `CentralPackageTransitivePinningEnabled`: una dependencia indirecta con `PackageVersion` usa esa versión (útil para parchear una vulnerabilidad transitiva). Para un caso puntual existe `VersionOverride`, y para un paquete en todos los proyectos, `GlobalPackageReference`.

| Regla (al restaurar) | Error |
|---|---|
| `PackageReference` con `Version` y CPM activo | NU1008 |
| Paquete sin `PackageVersion` | NU1010 |
| Versión flotante (`4.*`) en `PackageVersion` | NU1011 |

---

## Documentación

| Documento | Contenido |
|---|---|
| [docs/guia-poo-autoshop.pdf](docs/guia-poo-autoshop.pdf) | Guía general (3.ª edición, 17 hojas): cada concepto de POO señalado en el archivo y la línea del proyecto donde se aplica, y un mapa de dónde vive cada lección de la 12 a la 36 |
| [docs/bajo-nivel/](docs/bajo-nivel/) | Siete guías a bajo nivel (IL, metadatos, distribución en memoria y código ARM64 del JIT), obtenidas compilando este proyecto |
| [docs/lo-que-no-haria.pdf](docs/lo-que-no-haria.pdf) | Antipatrones (2.ª edición, 25 hojas): 40 reglas de «lo que no haría» para los conceptos de las lecciones 1 a 11, cada una comprobada contra el código actual. 13 fallos siguen abiertos, 3 ya están resueltos, y el documento cierra con un plan de refactor por prioridad |
| [docs/fuentes/](docs/fuentes/) | Fuentes HTML/Python de las guías y cómo regenerar los PDF cuando cambie el código |
| [docs/sealed-herencia-propiedades-polimorfismo.pdf](docs/sealed-herencia-propiedades-polimorfismo.pdf) | Primera versión: `sealed`, herencia y polimorfismo |
| [docs/sobrecarga-de-metodos.pdf](docs/sobrecarga-de-metodos.pdf) | Primera versión: sobrecarga de métodos |

Guías de bajo nivel:

1. [El objeto por dentro (herencia)](docs/bajo-nivel/01-herencia.pdf)
2. [Cómo se despacha una llamada (polimorfismo)](docs/bajo-nivel/02-polimorfismo.pdf)
3. [Propiedades y accesibilidad (encapsulamiento)](docs/bajo-nivel/03-encapsulamiento.pdf)
4. [Contratos en los metadatos (interfaces)](docs/bajo-nivel/04-interfaces.pdf)
5. [Cerrar la jerarquía (`sealed`)](docs/bajo-nivel/05-sealed.pdf)
6. [Una decisión al compilar (sobrecarga)](docs/bajo-nivel/06-sobrecarga.pdf)
7. [Ranuras sin código (clases abstractas)](docs/bajo-nivel/07-clases-abstractas.pdf)

Las referencias de la guía general y las medidas de las guías 1 y 3 están al día con la lección 36 (por ejemplo, `Camion` ocupa 152 bytes desde que la lección 24 añadió `Propietario`, y `VelocidadActual` guarda su valor con `field`).
