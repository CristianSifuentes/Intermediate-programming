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