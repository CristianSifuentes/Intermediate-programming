# Intermediate-programming
In this module, we will cover intermediate-level programming concepts, such as object-oriented programming, as well as how to write code with this programming paradigm in mind.

# Herencia en POO
Herencia es un concepto de la programación orientada a objetos. El cual es un mecanismo que permite derivar una clase a otra clase.

En otras palabras, tendremos unas clases que serán hijos, y otras clases que serán padres.

Las clases hijas pueden utilizar tanto sus métodos y propiedades como de la clase padre, siempre que su modificador de acceso lo permita.

Cuando heredamos de una clase padre únicamente podemos hacerlo de una sola clase. No podemos heredar de dos clases

# Declaración de constructores

Cuando creamos un constructor declaramos un método sin retorno y que se llama igual que la clase.

.Net nos genera por defecto a través de la clase object el constructor por defecto, el cual es un constructor vacío sin argumentos. Pero, qué pasa si queremos tener uno personalizado, y la clase padre también posee un constructor.

Para ello debemos de seguir la jerarquía de que ambos constructores se van a ejecutar. Para ello deberemos de indicar desde el constructor de la clase hijo que parámetros vamos a pasar a la clase padre.

Los parámetros que vamos a enivar desde la clase hijo a la clase padre los indicaremos utilizando  :base(parametros) 


# Una clase hijo es también tipo de la clase padre

Una clase hijo no solo hereda los métodos y propiedades de la clase padre. Sino que además también hereda el tipo de la clase padre.


# El polimorfismo en POO

1. ¿Qué es el polimorfismo en POO?
La palabra polimorfismo significa muchas formas.

En programación orientada a objetos, permite que diferentes clases respondan de manera distinta ante una misma operación o contrato.

Por ejemplo, podemos tener un método MostrarInformacion() en la clase base Vehiculo y sobrescribirlo en Moto y Coche.
2. Polimorfismo dinámico (Runtime)
Se produce cuando el método que se ejecutará se determina durante la ejecución del programa.

En C# utilizamos principalmente:
- virtual: permite sobrescribir un método.
- override: proporciona una implementación diferente en la clase derivada.
- abstract: obliga a las clases derivadas concretas a implementar el método.


# Polimorfismo estático en C#
2.1 – Utilizando la palabra clave new
Para indicar que queremos sobrescribir un método debemos hacerlo utilizando la palabra reservada new antes del nombre del método en la clase hijo. La cual nos crea una nueva versión del método, únicamente para esa clase.

Con ello lo que conseguimos es permitir que llamando “al mismo método” se realicen acciones diferentes.

La diferencia central es que virtual + override habilita el polimorfismo en tiempo de ejecución (se ejecuta la versión del objeto real), mientras que new oculta el miembro de la clase base (se ejecuta según el tipo de la variable o referencia).

1. virtual y override (Polimorfismo real)

• virtual se coloca en la clase base para permitir que las clases derivadas redefinan el miembro (método, propiedad, indexador o evento).
• override se coloca en la clase derivada para reemplazar la implementación base.
• Enlace: Se resuelve según el tipo real del objeto en tiempo de ejecución. Si tienes una referencia de tipo Base apuntando a una instancia de Derivada, se invoca el método override de Derivada.

2. new (Ocultamiento de miembros)

• new crea un miembro independiente en la clase derivada con el mismo nombre, ocultando el de la clase base (funcione o no como virtual).
• Enlace: Se resuelve según el tipo declarado de la variable/referencia en tiempo de compilación. Si usas una variable de tipo Base que contiene una instancia de Derivada, se ejecutará el método de Base, no el marcado con new en Derivada.

# Encapsulamiento en programacion orientada a objetos

Decimos que el encapsulamiento en la programación orientada a objetos es cuando limitamos el acceso o damos un acceso restringido de una propiedad a los elementos que necesita un miembro y no a ninguno más. 

El elemento más común de encapsulamiento son las clases, donde encapsulamos y englobamos tanto métodos como propiedades. 

Otro ejemplo muy común de encapsulamiento son los getters y setters de las propiedades dentro de una clase. Por defecto nos dan el valor “normal” pero podemos modificarlos para que cambie.

# 1.1 – Modificadores de acceso

 
Como hemos podido comprobar, el encapsulamiento va ligado a los modificadores de acceso, los cuales están explicados en el propio post destinado a los modificadores de acceso.(link)

Conviene bien recordarlos de todas maneras.

Public acceso total
Private, acceso únicamente desde la clase o struct que los contiene
Internal, acceso desde el mismo Proyecto
Protected desde la misma clase o desde las clases que heredan
Protected internal, combina protected e internal y nos permite acceder desde el mismo Proyecto o de clases que la derivan.
Private protected, que permite acceder desde la clase actual o de la que derivan de ella.


2 - Abstracción en programación orientada a objetos
Nota: no confundir con abstracción en C# (post en el futuro).

La abstracción es un concepto muy similar al de la encapsulación, con la diferencia principal de que la abstracción nos permite representar el mundo real de una forma mas sencilla. Podríamos definirlo también como la forma de identificar funcionalidades necesarias sin entrar en detalle de lo que estamos haciendo. 

El ejemplo mas claro es cuando frenamos en el coche, para nosotros, el usuario, es únicamente pisar el freno, pero por detrás el coche realiza una gran cantidad de acciones. También imaginad que en todos los coches el conductor frena de la misma manera, independientemente de si los frenos son de disco o de tambor. Mientras que el coche realiza diferentes acciones.

Pisar el freno sería el nivel de abstracción. 
 

3 – Diferencias entre encapsulamiento y abstracción 
Abstraccion	Encapsulamiento
Búsca la solución en el diseño	Búsca la solución en la implementación
Únicamente información relevante	Ocultación de código para protegerlo
Centrado en la ejecución	Centrado en ejecución


1 - Qué es una interfaz en programación orientada a objetos
Una interfaz es un contrato entre dos entidades, esto quiere decir que una interfaz provee un servicio a una clase consumidora. Por ende, la interfaz solo nos muestra la declaración de los métodos que esta posee, no su implementación, permitiendo así su encapsulamiento.

Aunque esta regla de utilizar únicamente la cabecera del método en la interfaz puede verse afectada en C#8, como ya vimos en el avance, ya que va a permitir añadir cuerpo en la declaración en las interfaces, pero por ahora, no se puede

Una interfaz se define utilizando la palabra reservada “interfaz”. Y por norma general, indicamos en el nombre que es una interfaz haciendo empezar el nombre de la misma por la letra I mayúscula. 