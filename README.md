# Intermediate Programming (C# / .NET)

Módulo de programación intermedia centrado en la **Programación Orientada a Objetos (POO)** con C#: qué es cada concepto, cómo se escribe y cuándo conviene usarlo.

Los ejemplos se apoyan en el proyecto `AutoShop` (clases `Vehiculo`, `Coche`, `Moto`, `Document`, interfaces `IInspeccionable`, `IEvaluable`, etc.).

## Contenido

1. [Herencia](#1-herencia)
2. [Polimorfismo](#2-polimorfismo)
3. [Encapsulamiento](#3-encapsulamiento)
4. [Abstracción](#4-abstracción)
5. [Interfaces](#5-interfaces)
6. [Modificador `sealed`](#6-modificador-sealed)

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
    public abstract void Acelerar();
}

public class Coche : Vehiculo
{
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
| `IInspeccionable` | `void Inspeccionar()` | Contrato de comportamiento + polimorfismo por interfaz | `Coche`, `Moto`, `Triciclo` |
| `IEvaluable` | `bool EstaAprobado { get; }`<br>`DateTime FechaEvaluacion { get; }`<br>`string Observaciones { get; }`<br>`void Evaluar(bool aprobado, string observaciones)` | Propiedades de solo lectura en el contrato; la implementación añade `private set` y el estado solo cambia vía `Evaluar` | `Moto` |
| `IImprimible` | `void Ejecutar()` | Implementación explícita | `Document` |
| `IExportable` | `void Ejecutar()` | Implementación explícita (mismo nombre y firma que `IImprimible`) | `Document` |
| `IPieza` | `decimal Area()`<br>`decimal Perimetro()` | Interfaz como capacidad ajena a la jerarquía `Vehiculo` | `Cuadrado` |
| `IRegistroInspeccion` | `string this[int index] { get; set; }`<br>`int TotalObservaciones { get; }` | Indexadores en interfaces | `RegistroInspeccion` |

#### Mapa de implementaciones

```text
Vehiculo
├── Coche (sealed)  : IInspeccionable
├── Moto            : IInspeccionable, IEvaluable
└── Mixto
    └── Triciclo    : IInspeccionable

Document            : IImprimible, IExportable   (implementación explícita)
Cuadrado            : IPieza
RegistroInspeccion  : IRegistroInspeccion
```

#### Uso en `Program.cs`

- `List<IInspeccionable>` agrupa `Moto`, `Coche` y `Triciclo` (clases distintas, incluso en distintos niveles de la jerarquía) y llama a `Inspeccionar()` sin conocer el tipo concreto.
- `Document` solo expone `Ejecutar()` mediante un *cast* a la interfaz: `((IImprimible)documento).Ejecutar()` / `((IExportable)documento).Ejecutar()`. Sin el *cast*, `documento.Ejecutar()` no compila.
- `Mixto` no implementa `IInspeccionable`, pero su derivada `Triciclo` sí: una interfaz puede añadirse en cualquier nivel de la herencia.
- `moto.Evaluar(...)` asigna aprobación, observaciones y `FechaEvaluacion` de una sola vez.
- `RegistroInspeccion` se recorre con el indexador (`registro[i]`) hasta `TotalObservaciones`.
- `IPieza pieza = new Cuadrado(5m)` calcula área y perímetro a través del contrato.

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

public class Deportivo : Coche { } // ❌ Error: no se puede heredar de una clase sellada
```

Como implementa interfaces, una clase sellada **sigue participando en el polimorfismo** basado en interfaces.

### 6.2 `sealed override` en métodos y propiedades

Sobrescribe un miembro y **bloquea futuras sobrescrituras** en las clases que deriven de ella.

```csharp
public class Coche : Vehiculo
{
    public sealed override void Acelerar() => Console.WriteLine("Acelerando automóvil...");
}

public class Deportivo : Coche
{
    public override void Acelerar() { } // ❌ Error: Acelerar está sellado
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
