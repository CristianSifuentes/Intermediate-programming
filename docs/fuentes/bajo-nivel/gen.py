# Genera las guías de docs/bajo-nivel/ (HTML → PDF con Chrome sin cabecera).
#   python3 docs/fuentes/bajo-nivel/gen.py                     → las siete
#   python3 docs/fuentes/bajo-nivel/gen.py 01-herencia         → solo esa
# OUTDIR=/otra/carpeta cambia dónde se escriben los PDF.
import os, pathlib, subprocess, sys, tempfile

OUT = pathlib.Path(os.environ.get("OUTDIR", pathlib.Path(__file__).resolve().parents[2] / "bajo-nivel"))
OUT.mkdir(parents=True, exist_ok=True)
HERE = pathlib.Path(tempfile.mkdtemp(prefix="bajo-nivel-"))   # HTML intermedio, fuera del repositorio
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@page { size: A4; margin: 17mm 17mm 19mm; }
:root{--ink:#14213d;--paper:#ffffff;--line:#d9d4c7;--muted:#6b6f7b;--code:#0f1729}
*{box-sizing:border-box}
html,body{margin:0;background:var(--paper);color:var(--ink);font-family:"Avenir Next","Helvetica Neue",Helvetica,Arial,sans-serif;
  font-size:10pt;line-height:1.55;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.runfoot{position:fixed;bottom:-11mm;left:0;right:0;display:flex;justify-content:space-between;font-size:7pt;letter-spacing:.16em;
  text-transform:uppercase;color:var(--muted);border-top:.4pt solid var(--line);padding-top:1.6mm}
.mast{border-bottom:.7mm solid var(--ink);padding-bottom:4mm;margin-bottom:5mm;display:flex;gap:6mm;align-items:flex-end}
.mast .num{font-family:"Didot","Bodoni 72",Georgia,serif;font-size:64pt;line-height:.78;color:var(--c)}
.mast .kick{font-size:7.4pt;letter-spacing:.3em;text-transform:uppercase;color:var(--c)}
.mast h1{font-family:"Didot","Bodoni 72",Georgia,serif;font-weight:400;font-size:28pt;line-height:1.05;margin:1mm 0 0}
.mast .sub{font-size:9.6pt;color:var(--muted);margin-top:1.5mm}
.lead{font-size:10.6pt;border-left:1.2mm solid var(--c);padding:1mm 0 1mm 4mm;margin:0 0 5mm}
h2{font-family:"Didot","Bodoni 72",Georgia,serif;font-weight:400;font-size:17pt;margin:7mm 0 2.5mm;break-after:avoid}
h2 span{color:var(--c);font-family:"Avenir Next",Helvetica,sans-serif;font-size:9pt;letter-spacing:.2em;margin-right:2mm;vertical-align:3px}
h3{font-size:10.5pt;margin:4mm 0 1.5mm;color:var(--c);break-after:avoid}
p{margin:0 0 2.6mm} ul{margin:0 0 3mm;padding-left:5mm} li{margin-bottom:1.2mm}
code{font-family:"SF Mono",Menlo,Consolas,monospace;font-size:8.3pt;background:#efece3;padding:.2mm 1mm;border-radius:1mm}
pre{background:var(--code);color:#e6e9f2;border-radius:2mm;padding:5.4mm 4mm 3.2mm;margin:2mm 0 3.5mm;font-size:7.8pt;line-height:1.45;
  white-space:pre-wrap;position:relative;break-inside:avoid;font-family:"SF Mono",Menlo,Consolas,monospace}
pre code{background:none;padding:0;font-size:inherit}
pre .c{color:#7d879c;font-style:italic} pre .k{color:#ff9e7a} pre .h{background:rgba(255,214,102,.2);border-radius:.6mm} pre .g{color:#b8e68c}
pre .file{position:absolute;top:1.5mm;right:3mm;font-size:6.5pt;color:#7d879c;letter-spacing:.06em;font-style:normal}
table{width:100%;border-collapse:collapse;margin:1.5mm 0 4mm;font-size:8.6pt;break-inside:avoid}
th{text-align:left;font-size:6.8pt;letter-spacing:.15em;text-transform:uppercase;color:var(--muted);font-weight:600;border-bottom:.4mm solid var(--ink);padding:1.3mm 2mm}
td{border-bottom:.25mm solid var(--line);padding:1.4mm 2mm;vertical-align:top}
td:first-child{font-weight:600;color:var(--c)}
.mono td{font-family:"SF Mono",Menlo,monospace;font-size:7.8pt;font-weight:400}
.mono td:first-child{color:var(--ink)}
.box{border:.3mm solid var(--line);border-radius:2mm;padding:3mm 4mm;background:#fff;margin:2mm 0 4mm}
.box.exp,.box.warn{break-inside:avoid}
.box h4{margin:0 0 1.4mm;font-size:7.2pt;letter-spacing:.2em;text-transform:uppercase;color:var(--c)}
.box.exp{background:#f5f3ec} .box.exp h4{color:var(--ink)}
.box.warn{border-color:#e2b8a8;background:#fdf4ef} .box.warn h4{color:#a3242f}
.box.key{border-left:1.2mm solid var(--c)}
.box ul{margin:0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.mem{display:grid;grid-template-columns:16mm 1fr 22mm;font-family:"SF Mono",Menlo,monospace;font-size:7.8pt;break-inside:avoid;margin:2mm 0 4mm;border:.3mm solid var(--line);border-radius:2mm;overflow:hidden}
.mem div{padding:1.1mm 2mm;border-bottom:.25mm solid var(--line)}
.mem .o{color:var(--muted);text-align:right} .mem .s{color:var(--muted)}
.mem .hdr{background:#e9e6dc} .mem .v{background:#fdf0e9} .mem .vm{background:#e8f3f6} .mem .ca{background:#eef4ec} .mem .pad{color:#a3242f;font-style:italic}
.src{font-size:8pt;color:var(--muted);border-top:.3mm solid var(--line);padding-top:2.5mm;margin-top:6mm}
"""

def page(num, color, kicker, title, sub, lead, body, slug, commit="27585df"):
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{num} · {title} · AutoShop a bajo nivel</title>
<style>{CSS}</style></head><body style="--c:{color}">
<div class="mast"><div class="num">{num}</div><div><div class="kick">{kicker} · AutoShop · C# 15 · .NET 11 · ARM64</div><h1>{title}</h1><div class="sub">{sub}</div></div></div>
<p class="lead">{lead}</p>
{body}
<div class="src"><b>Cómo se obtuvieron los datos.</b> Todo el IL, los atributos de metadatos, los offsets y el ensamblador de este documento salen del código real de AutoShop
(commit <code>{commit}</code>), compilado en Release con el SDK 11.0.100 en un Mac ARM64. El IL se leyó con un desensamblador propio basado en reflexión;
los offsets, con <code>[UnsafeAccessor]</code> y <code>Unsafe.ByteOffset</code>; el código máquina, con la variable de entorno <code>DOTNET_JitDisasm</code>.
Las direcciones de memoria cambian en cada ejecución; las estructuras, no. Los códigos de error se comprobaron compilando cada caso.</div>
</body></html>"""

DOCS = {}

# ---------------------------------------------------------------- 01 HERENCIA
DOCS["01-herencia"] = dict(commit="b247ec7", num="01", color="#c2562f", kicker="Herencia a bajo nivel", title="El objeto por dentro",
 sub="Memoria, offsets, constructores en IL y por qué solo hay una clase base",
 lead="Para el runtime, heredar no es una relación abstracta: es una <b>disposición de bytes</b>. Los campos de la base ocupan siempre las mismas posiciones, y por eso un <code>Camion</code> puede usarse como <code>Vehiculo</code> sin convertir nada: es el mismo puntero.",
 body="""
<h2><span>1</span>Un Camion en el heap, byte a byte</h2>
<p>Medido en tu proyecto con <code>[UnsafeAccessor]</code>, que da una referencia directa a cada campo privado, y <code>Unsafe.ByteOffset</code>, que calcula su distancia al inicio del objeto. El offset se cuenta desde la dirección que guarda la variable:</p>
<div class="mem">
<div class="o hdr">−8</div><div class="hdr">cabecera del objeto (sync block: hash, lock)</div><div class="s hdr">8 B</div>
<div class="o hdr">+0</div><div class="hdr"><b>MethodTable*</b> → describe el tipo real: Camion</div><div class="s hdr">8 B</div>
<div class="o v">+8</div><div class="v">Vehiculo.&lt;Marca&gt;k__BackingField · string</div><div class="s v">8 B ref</div>
<div class="o v">+16</div><div class="v">Vehiculo.&lt;Modelo&gt;k__BackingField · string</div><div class="s v">8 B ref</div>
<div class="o v">+24</div><div class="v">Vehiculo.&lt;NumeroRuedas&gt; · int <span class="pad">+ 4 B de relleno</span></div><div class="s v">4 B</div>
<div class="o v">+32</div><div class="v">Vehiculo.&lt;VelocidadMaxima&gt; · decimal <span class="s">(field)</span></div><div class="s v">16 B</div>
<div class="o v">+48</div><div class="v">Vehiculo.&lt;VelocidadActual&gt; · decimal <span class="s">(field)</span></div><div class="s v">16 B</div>
<div class="o vm">+64</div><div class="vm">VehiculoMotorizado.&lt;TipoCombustible&gt; · string</div><div class="s vm">8 B ref</div>
<div class="o vm">+72</div><div class="vm">VehiculoMotorizado.&lt;Propietario&gt; · Cliente?</div><div class="s vm">8 B ref</div>
<div class="o vm">+80</div><div class="vm">VehiculoMotorizado.&lt;MotorEncendido&gt; · bool <span class="pad">+ 7 B de relleno</span></div><div class="s vm">1 B</div>
<div class="o vm">+88</div><div class="vm">VehiculoMotorizado.&lt;PotenciaMotor&gt; · decimal</div><div class="s vm">16 B</div>
<div class="o ca">+104</div><div class="ca">Camion.&lt;NumeroEjes&gt; · int <span class="pad">+ 4 B de relleno</span></div><div class="s ca">4 B</div>
<div class="o ca">+112</div><div class="ca">Camion.&lt;CapacidadCarga&gt; · decimal</div><div class="s ca">16 B</div>
<div class="o ca">+128</div><div class="ca">Camion.&lt;CargaActual&gt; · decimal</div><div class="s ca">16 B</div>
</div>
<p>Total: 8 de cabecera + 144 = <b>152 bytes</b>, exactamente lo que midió <code>GC.GetAllocatedBytesForCurrentThread()</code> al hacer <code>new Camion(...)</code>. En la edición anterior eran 144: la lección 24 añadió <code>Propietario</code>, una referencia de 8 bytes que desplazó todo lo que viene detrás en <code>VehiculoMotorizado</code> y <code>Camion</code>.</p>
<div class="box key"><h4>Cuatro lecciones de esta tabla</h4><ul>
<li><b>La base va primero y no se mueve.</b> Vehiculo ocupa +8…+63 en <i>todos</i> sus derivados. Por eso un método compilado para <code>Vehiculo</code> sabe que <code>Marca</code> está en +8, sea el objeto un Camion o una Moto.</li>
<li><b>El runtime reordena los campos dentro de cada clase</b> (<code>LayoutKind.Auto</code>). En los metadatos, el primer campo de Vehiculo es <code>&lt;VelocidadMaxima&gt;</code>; en memoria está en +32. Aquí agrupó primero las referencias (más fáciles de recorrer para el GC), luego el <code>int</code> y al final los <code>decimal</code>. Con <code>field</code> (lección 34) ya no hay <code>_velocidadActual</code>: el campo lo nombra el compilador, igual que en una auto-propiedad.</li>
<li><b>El relleno es real.</b> Un <code>bool</code> ocupa 8 bytes efectivos porque el <code>decimal</code> siguiente necesita alinearse a 8.</li>
<li><b>Herencia simple por construcción.</b> Si Camion tuviera dos clases base, las dos querrían sus campos a partir de +8. Por eso C# da <b>CS1721</b> («no puede tener varias clases base»).</li>
</ul></div>
<p>Otros tamaños medidos: <code>new object()</code> = 24 B (el mínimo de un objeto en 64 bits), <code>Cuadrado</code> = 32 B (cabecera + MethodTable + un decimal), <code>Triciclo</code> = 120 B, <code>Moto</code> = 168 B (dos <code>DateTime?</code> de 16 B, el <code>TimeProvider</code> de la lección 30…).</p>

<h3>La prueba del JIT</h3>
<p>El getter de <code>Marca</code> se compila a una sola instrucción ARM64 que lee el offset +8 de la tabla anterior:</p>
<pre><span class="file">JIT · Calls.GetMarca(Vehiculo) · FullOpts</span>ldr     x0, [x0, <span class="h">#0x08</span>]      <span class="c">// x0 = objeto; lee 8 bytes en +8 → la referencia a Marca</span>
ret     lr</pre>

<h2><span>2</span>Constructores: lo que el compilador escribe por ti</h2>
<p>Un constructor es un método llamado <code>.ctor</code>. Este es el IL real del de <code>Triciclo</code>:</p>
<pre><span class="file">IL · Triciclo::.ctor(String, String, Decimal, Decimal, String, String)</span>IL_0000: ldarg.0
IL_0001: ldsfld   String::Empty
IL_0006: <span class="h">stfld    Triciclo::&lt;TipoManillar&gt;k__BackingField</span>   <span class="c">// ① inicializador de campo (= string.Empty)</span>
IL_000b: ldarg.0                                            <span class="c">// this</span>
IL_000c: ldarg.1 … ldarg.3                                  <span class="c">// marca, modelo, velocidadMaxima</span>
IL_000f: <span class="h">ldc.i4.3</span>                                           <span class="c">// ② el literal 3 de : base(..., 3, ...)</span>
IL_0010: ldarg.s 4 · ldarg.s 5                              <span class="c">// potencia, combustible</span>
IL_0014: <span class="h">call     VehiculoMotorizado::.ctor(...)</span>          <span class="c">// ③ constructor de la base</span>
IL_0019: ldarg.0 · ldarg.s 6
IL_001c: call     Triciclo::set_TipoManillar(String)        <span class="c">// ④ el cuerpo que tú escribiste</span>
IL_0021: ret</pre>
<div class="box key"><h4>El orden real de construcción</h4><ul>
<li><b>① Los inicializadores de campo se ejecutan ANTES que el constructor de la base.</b> Es uno de los detalles menos conocidos de C#. En <code>Moto</code>, <code>Observaciones = string.Empty</code> se asigna antes de llamar a <code>VehiculoMotorizado::.ctor</code>.</li>
<li><b>③ La base se llama con <code>call</code>, no con <code>callvirt</code>:</b> se sabe exactamente qué constructor es, no hay despacho.</li>
<li>Después de la base se ejecuta tu cuerpo. La secuencia completa de un Triciclo: inicializadores de Triciclo → inicializadores de VehiculoMotorizado → inicializadores de Vehiculo → <code>Object::.ctor</code> → cuerpo de Vehiculo → cuerpo de VehiculoMotorizado → cuerpo de Triciclo.</li>
</ul></div>
<h3>: this(…) no repite los inicializadores</h3>
<pre><span class="file">IL · Coche::.ctor()</span>IL_0000: ldarg.0
IL_0001: ldsfld   String::Empty        <span class="c">// marca</span>
IL_0006: ldsfld   String::Empty        <span class="c">// modelo</span>
IL_000b: <span class="h">ldsfld   Decimal::Zero</span>        <span class="c">// 0m  → campo estático, no una constante</span>
IL_0010: ldc.i4.4                      <span class="c">// ruedas</span>
IL_0011: ldc.i4.s 100
IL_0013: <span class="h">newobj   Decimal::.ctor(Int32)</span> <span class="c">// 100m → se construye un decimal en tiempo de ejecución</span>
IL_0018: ldstr    "Gasolina"
IL_001d: ldsfld   String::Empty
IL_0022: call     Coche::.ctor(String, String, Decimal, Int32, Decimal, String, String)
IL_0027: ret</pre>
<p>Fíjate en lo que <b>no</b> aparece: ni <code>stfld Coche::&lt;Traccion&gt;</code> ni el <code>newarr Neumatico</code> que rellena <code>_neumaticos</code> con cuatro neumáticos nuevos (lección 23). Los dos están en el constructor completo, el que llama a <code>base</code>. El compilador solo emite los inicializadores ahí; si también los pusiera en los que llaman a <code>this</code>, cada campo se inicializaría dos veces, y aquí se crearían dos arreglos.</p>
<p>Y otra lección del mismo IL: <b><code>decimal</code> no es un tipo primitivo del CLR</b>. <code>0m</code> es <code>Decimal.Zero</code> y <code>100m</code> es un <code>newobj</code>. Por eso las operaciones con decimal son llamadas a métodos, no instrucciones de la CPU (ver doc. 03).</p>
<div class="box warn"><h4>Consecuencia en tu código</h4><code>VehiculoMotorizado</code> valida <code>potenciaMotor</code> <i>después</i> de <code>: base(...)</code>. Si la potencia es inválida, el constructor de <code>Vehiculo</code> ya se ejecutó cuando salta la excepción. Aquí no pasa nada, porque el objeto incompleto se descarta y el GC lo recoge. Pero si la base tuviera efectos externos (registrar el vehículo en una lista, abrir un fichero…), quedarían hechos. Si necesitas validar antes, hazlo en un método estático y pasa su resultado al <code>base(...)</code>.</div>

<h2><span>3</span>Errores del compilador relacionados</h2>
<table><tr><th>Código</th><th>Cuándo</th><th>Por qué, a bajo nivel</th></tr>
<tr><td>CS7036</td><td>La base no tiene constructor sin parámetros y no escribes <code>: base(...)</code></td><td>El compilador intenta emitir <code>call Base::.ctor()</code> y ese método no existe</td></tr>
<tr><td>CS1721</td><td>Dos clases base</td><td>Solo una disposición de campos puede empezar en +8</td></tr>
<tr><td>CS0509</td><td>Heredar de una clase <code>sealed</code></td><td>El tipo lleva el flag <code>Sealed</code> en metadatos</td></tr>
<tr><td>CS0108</td><td>Un miembro de la derivada oculta uno de la base sin <code>new</code></td><td>Es un <i>warning</i>; en AutoShop es error por <code>TreatWarningsAsErrors</code></td></tr>
</table>
""")

# ---------------------------------------------------------------- 02 POLIMORFISMO
DOCS["02-polimorfismo"] = dict(num="02", color="#7b3fa0", kicker="Polimorfismo a bajo nivel", title="Cómo se despacha una llamada",
 sub="callvirt, la vtable en ARM64 y la desvirtualización guiada por perfil",
 lead="El polimorfismo tiene dos momentos. El <b>compilador de C#</b> decide qué <i>método</i> se llama (la sobrecarga) y lo deja escrito en el IL. El <b>JIT y el runtime</b> deciden qué <i>implementación</i> se ejecuta (el override), y eso cuesta, según el caso, de 0 a 3 lecturas de memoria.",
 body="""
<h2><span>1</span>Lo que deja escrito el compilador</h2>
<pre><span class="file">IL · métodos de prueba compilados en Release</span><span class="c">// CallVirtual(Vehiculo v)        => v.Acelerar();</span>
callvirt  Vehiculo::Acelerar()
<span class="c">// CallSealedClass(Coche c)       => c.Acelerar();</span>
callvirt  <span class="h">Vehiculo::Acelerar()</span>            <span class="c">// ¡no Coche::Acelerar!</span>
<span class="c">// CallSealedOverride(Camion c)   => c.Arrancar();</span>
callvirt  <span class="h">VehiculoMotorizado::Arrancar()</span>  <span class="c">// ¡no Camion::Arrancar!</span>
<span class="c">// CallNonVirtual(Vehiculo v)     => v.Acelerar(30m);</span>
callvirt  <span class="h">Vehiculo::Acelerar(Decimal)</span>     <span class="c">// callvirt… en un método NO virtual</span></pre>
<div class="box key"><h4>Dos reglas que casi nadie conoce</h4><ul>
<li><b>El IL apunta al método que creó la entrada en la vtable, no al override.</b> Aunque la variable sea <code>Coche</code>, el token es <code>Vehiculo::Acelerar</code>. El compilador de C# no desvirtualiza nunca: le pasa al JIT la información y es el JIT quien decide.</li>
<li><b>C# usa <code>callvirt</code> incluso para métodos no virtuales.</b> <code>callvirt</code> obliga al runtime a comprobar que el objeto no es <code>null</code> antes de llamar. Es la forma en que C# garantiza la <code>NullReferenceException</code> en el punto de la llamada. El JIT ve que el método no es virtual y lo convierte en una llamada directa.</li>
</ul></div>
<p>Excepción: dentro de la propia clase, sobre <code>this</code>, C# emite <code>call</code>. En <code>MostrarInformacion</code> el IL tiene <code>call Vehiculo::get_Marca()</code> (no virtual, y <code>this</code> no puede ser null) pero <code>callvirt Vehiculo::get_Tipo()</code> (abstracto, hay que despachar).</p>

<h2><span>2</span>La vtable en ARM64, instrucción a instrucción</h2>
<pre><span class="file">JIT · Calls.CallVirtual(Vehiculo) · FullOpts · 32 bytes</span>ldr     x1, [x0]            <span class="c">// ① x0 = objeto → lee su MethodTable* (offset +0)</span>
ldr     x1, [x1, #0x40]     <span class="c">// ② MethodTable + 0x40 → puntero al primer bloque de la vtable</span>
ldr     x1, [x1, <span class="h">#0x30</span>]     <span class="c">// ③ bloque + 0x30 → dirección del código de Acelerar en ESTE tipo</span>
blr     x1                  <span class="c">// ④ salto indirecto</span></pre>
<p>¿Por qué <code>0x30</code>? Porque la vtable se rellena en orden de declaración, empezando por los virtuales de <code>Object</code>:</p>
<table class="mono"><tr><th>Ranura</th><th>Offset en el bloque</th><th>Método</th><th>Introducido por</th></tr>
<tr><td>0–3</td><td>0x00–0x18</td><td>ToString · Equals · GetHashCode · Finalize</td><td>Object</td></tr>
<tr><td>4</td><td>0x20</td><td>get_Tipo</td><td>Vehiculo (abstract)</td></tr>
<tr><td>5</td><td>0x28</td><td>DetalleEspecifico</td><td>Vehiculo (abstract)</td></tr>
<tr><td>6</td><td><b>0x30</b></td><td><b>Acelerar()</b></td><td>Vehiculo (virtual)</td></tr>
<tr><td>7</td><td><b>0x38</b></td><td><b>Arrancar()</b></td><td>VehiculoMotorizado (abstract)</td></tr>
<tr><td>8</td><td>siguiente bloque</td><td>Inspeccionar()</td><td>VehiculoMotorizado (abstract)</td></tr></table>
<p>Lo confirma el ensamblador de <code>CallAbstract(VehiculoMotorizado)</code>: es idéntico al anterior salvo por <code>ldr x1, [x1, #0x38]</code>. Cada bloque guarda 8 ranuras (8 × 8 bytes), por eso la ranura 8 ya está en otro bloque.</p>
<div class="box key"><h4>override frente a new, en metadatos</h4><ul>
<li><code>Vehiculo.Acelerar()</code> tiene los flags <code>Virtual | NewSlot</code>: <b>crea</b> la ranura 6.</li>
<li><code>Moto.Acelerar()</code> tiene solo <code>Virtual</code> (sin <code>NewSlot</code>): <b>reutiliza</b> la ranura 6. Por eso, con la misma instrucción ③, cada tipo salta a su versión.</li>
<li>Un método con <code>new</code> llevaría <code>NewSlot</code> otra vez: ranura nueva, y la 6 seguiría apuntando a la versión de la base. Por eso el ocultamiento depende del tipo de la variable.</li>
</ul></div>

<h2><span>3</span>Desvirtualización guiada por perfil (PGO)</h2>
<p>El JIT de .NET compila cada método varias veces. En esta ejecución, <code>CallVirtual</code> pasó por tres versiones: <b>Tier0</b> (rápida de compilar), <b>Tier0 instrumentada</b> (cuenta qué tipos llegan) y <b>Tier1</b> (optimizada con esos datos). En el bucle de prueba solo llegaban objetos <code>Moto</code>, así que el Tier1 queda así:</p>
<pre><span class="file">JIT · Calls.CallVirtual(Vehiculo) · Tier1 con PGO · 92 bytes</span>ldr     x1, [x0]                 <span class="c">// MethodTable* del objeto</span>
movz/movk x2, #… <span class="c">              // dirección de la MethodTable de Moto</span>
<span class="h">cmp     x1, x2</span>                   <span class="c">// ¿es una Moto?</span>
bne     FALLBACK
movz/movk x0, #… <span class="c">              // la cadena "Acelerando motocicleta..."</span>
blr     Console.WriteLine        <span class="c">// ← Moto.Acelerar() INSERTADO en línea</span>
ret
FALLBACK:
ldr x1,[x0] · ldr x1,[x1,#0x40] · ldr x1,[x1,#0x30] · blr x1   <span class="c">// la vtable de siempre</span></pre>
<p>Esto es la <b>Guarded Devirtualization</b>: el JIT apuesta por el tipo más frecuente, lo comprueba con una comparación y, si acierta, se ahorra el despacho e incluso inserta el método. Llegó con el PGO dinámico, opcional en .NET 6 y activado por defecto desde .NET 8.</p>
<div class="box warn"><h4>Es heurístico</h4>En la misma ejecución, <code>CallAbstract</code> (que siempre recibía un <code>Camion</code>) se quedó en Tier1 con el despacho por vtable normal, sin guarda. El JIT decide en cada punto de llamada si le compensa; no lo des por hecho. Para forzar una llamada directa sin depender del perfil, usa <code>sealed</code> (doc. 05).</div>

<h2><span>4</span>Resumen de costes medidos</h2>
<table><tr><th>Llamada</th><th>Código máquina</th><th>Coste</th></tr>
<tr><td>Virtual / abstracta</td><td>3 <code>ldr</code> + <code>blr</code> indirecto</td><td>3 lecturas dependientes + salto no predecible</td></tr>
<tr><td>Interfaz</td><td>celda de indirección + stub del runtime</td><td>doc. 04</td></tr>
<tr><td>Virtual con GDV acertada</td><td><code>cmp</code> + llamada directa o código insertado</td><td>1 lectura + 1 comparación</td></tr>
<tr><td>Sobre tipo <code>sealed</code></td><td>llamada directa o código insertado</td><td>0 lecturas de despacho</td></tr>
<tr><td>No virtual</td><td>directa; el JIT suele insertarla</td><td>0</td></tr></table>
""")

# ---------------------------------------------------------------- 03 ENCAPSULAMIENTO
DOCS["03-encapsulamiento"] = dict(commit="b247ec7", num="03", color="#1f7a5a", kicker="Encapsulamiento a bajo nivel", title="Propiedades, campos y accesibilidad",
 sub="Qué genera cada forma de propiedad, qué cuesta y qué protege de verdad",
 lead="Para el CLR <b>no existen las propiedades</b> como tal: son métodos <code>get_X</code> / <code>set_X</code> más, a veces, un campo oculto. Y la accesibilidad (<code>private</code>, <code>protected</code>…) es una regla de los metadatos que comprueban el compilador y el runtime; no es una barrera física en la memoria.",
 body="""
<h2><span>1</span>Lo que genera cada forma de propiedad</h2>
<p>Leído de los metadatos de <code>AutoShop.Store.dll</code>:</p>
<table class="mono"><tr><th>Código C#</th><th>Campo generado</th><th>Métodos generados</th></tr>
<tr><td>Marca { get; init; }</td><td>&lt;Marca&gt;k__BackingField [Private, <b>InitOnly</b>]</td><td>get_Marca · set_Marca + <b>modreq(IsExternalInit)</b></td></tr>
<tr><td>PotenciaMotor { get; }</td><td>&lt;PotenciaMotor&gt;k__BackingField [Private, <b>InitOnly</b>]</td><td>get_PotenciaMotor · <b>sin setter</b></td></tr>
<tr><td>EstaAprobado { get; private set; }</td><td>&lt;EstaAprobado&gt;k__BackingField [Private]</td><td>get [Public] · set_EstaAprobado [<b>Private</b>]</td></tr>
<tr><td>MotorEncendido { get; protected set; }</td><td>&lt;MotorEncendido&gt;k__BackingField [Private]</td><td>get [Public] · set_MotorEncendido [<b>Family</b>]</td></tr>
<tr><td>TotalObservaciones =&gt; …Count</td><td>ninguno</td><td>get_TotalObservaciones</td></tr>
<tr><td>this[int index] { get; set; }</td><td>ninguno</td><td>get_Item · set_Item + <b>[DefaultMember("Item")]</b> en la clase</td></tr>
<tr><td>VelocidadActual { get; set =&gt; field = … }</td><td>&lt;VelocidadActual&gt;k__BackingField [Private]</td><td>get_VelocidadActual · set_VelocidadActual [Public]</td></tr></table>
<ul>
<li><b><code>{ get; }</code> genera un campo <code>InitOnly</code></b>, que es lo que en IL se llama <code>initonly</code> y en C# <code>readonly</code>. Solo un constructor puede escribirlo: el compilador emite <code>stfld</code> sobre él dentro del <code>.ctor</code> y lo prohíbe en cualquier otro sitio (CS0200).</li>
<li><b><code>field</code> (C# 14) genera exactamente el campo de una auto-propiedad.</b> Para el CLR no hay diferencia entre <code>{ get; set; }</code> y una propiedad con lógica que usa <code>field</code>: es trabajo del compilador.</li>
<li><b><code>private set</code> no crea otro campo:</b> solo cambia la visibilidad del método <code>set_X</code>. El campo de respaldo siempre es <code>Private</code>.</li>
<li><b><code>protected</code> se llama <code>Family</code> en metadatos</b>: «la familia» de la clase, es decir, ella y sus derivadas.</li>
<li><b>El indexador se llama <code>Item</code></b>, y <code>[DefaultMember("Item")]</code> le dice a otros lenguajes que es la propiedad por defecto. Por eso una clase no puede tener a la vez un indexador y una propiedad llamada <code>Item</code>.</li>
</ul>

<h2><span>2</span>¿Cuesta algo encapsular?</h2>
<pre><span class="file">JIT · Calls.GetMarca(Vehiculo) · FullOpts</span><span class="c">// C#: return v.Marca;      IL: callvirt Vehiculo::get_Marca()</span>
ldr     x0, [x0, #0x08]     <span class="c">// el getter desaparece: una lectura del campo en +8</span></pre>
<p>Un getter trivial se inserta en línea y cuesta lo mismo que leer el campo. Incluso dentro de <code>Acelerar(30m)</code> el JIT insertó <code>get_VelocidadActual</code>: aparece como <code>ldr q16, [x19, #0x30]</code>, una lectura de 16 bytes (un decimal entero) en el offset <b>+48</b>, que es justo donde vive <code>&lt;VelocidadActual&gt;k__BackingField</code> (doc. 01).</p>
<p>Lo que <b>no</b> se insertó es <code>set_VelocidadActual</code>. Desde la lección 34 su IL es muy corto:</p>
<pre><span class="file">IL · Vehiculo::set_VelocidadActual(Decimal) · set =&gt; field = Math.Clamp(value, 0, VelocidadMaxima)</span>IL_0000: ldarg.0                                             <span class="c">// this (para el stfld final)</span>
IL_0001: ldarg.1                                             <span class="c">// value</span>
IL_0002: ldsfld   Decimal::Zero                              <span class="c">// 0m</span>
IL_0007: ldarg.0
IL_0008: call     Vehiculo::get_VelocidadMaxima()
IL_000d: <span class="h">call     Math::Clamp(Decimal, Decimal, Decimal)</span>    <span class="c">// dos comparaciones de decimal dentro</span>
IL_0012: <span class="h">stfld    Vehiculo::&lt;VelocidadActual&gt;k__BackingField</span>   <span class="c">// 'field' = este campo</span>
IL_0017: ret</pre>
<p>Pero el JIT sí inserta <code>Math.Clamp</code> dentro del setter, y con él aparecen dos comparaciones de decimal, cada una una llamada a <code>DecCalc.VarDecCmpSub</code>. El setter resultante ya no es pequeño, así que el JIT no lo inserta en <code>Acelerar(30m)</code>: lo llama con <code>blr</code>.</p>
<div class="box key"><h4>decimal es software, no hardware</h4>La CPU sabe comparar <code>int</code> y <code>double</code> con una instrucción; <code>decimal</code> no. Cada <code>&lt;</code>, <code>&gt;</code> o <code>+</code> con decimales es una llamada a un operador de <code>System.Decimal</code> (en <code>Acelerar(30m)</code> se ve <code>DecCalc:DecAddSub</code>). Es la elección correcta para dinero y medidas exactas, pero cuesta varias veces más que <code>double</code>.</div>

<h2><span>3</span>Lo que la accesibilidad NO protege</h2>
<p>Este documento leyó los campos privados de <code>Camion</code> desde otro ensamblado, sin reflexión lenta:</p>
<pre><span class="file">laboratorio · lectura de un campo privado</span>[UnsafeAccessor(UnsafeAccessorKind.Field, Name = "&lt;CargaActual&gt;k__BackingField")]
static extern ref decimal Carga(Camion c);

Carga(camion) = 999_999m;   <span class="c">// compila y funciona: se salta Cargar() y su validación</span></pre>
<ul>
<li>La accesibilidad la comprueba el <b>compilador</b> (CS0200, CS1061…) y el <b>runtime</b> al resolver tokens. Pero la reflexión, <code>UnsafeAccessor</code> o el código <code>unsafe</code> pueden saltársela.</li>
<li>Encapsular sirve para que <b>el código correcto no pueda romper las invariantes por accidente</b>. No es una medida de seguridad contra código malicioso que se ejecuta en tu mismo proceso.</li>
<li>Curiosidad: desde otro ensamblado, <code>coche._neumaticos</code> no da «inaccesible» sino <b>CS1061</b> («no contiene una definición»). Los miembros privados de otro ensamblado ni siquiera entran en la búsqueda.</li>
</ul>

<h2><span>4</span>init: el setter que solo vale al construir</h2>
<p><code>Marca</code> y <code>Modelo</code> son <code>init</code> (<code>Vehiculo.cs:81-83</code>). Generan un <code>set_X</code> normal cuyo tipo de retorno lleva un <b>modificador obligatorio</b>: <code>void modreq(IsExternalInit)</code>. Un compilador que no entienda ese <code>modreq</code> no puede llamar al método. Y el campo de respaldo pasa a ser <code>InitOnly</code>, como el de <code>{ get; }</code>. C# solo permite llamarlo en un inicializador de objeto o en un constructor: <code>coche.Marca = "X"</code> da <b>CS8852</b>. En ejecución, la reflexión sí puede llamarlo. <code>NumeroRuedas</code> siguió otro camino: <code>protected set</code> (<code>Family</code>), porque una derivada puede necesitar cambiarlo después de construir.</p>

<h2><span>5</span>Errores del compilador relacionados</h2>
<table><tr><th>Código</th><th>Caso en AutoShop</th><th>Qué comprueba</th></tr>
<tr><td>CS0200</td><td><code>cuadrado.Lado = 1</code> · <code>moto.EstaAprobado = true</code></td><td>No hay <code>set_X</code>, o el que hay no es accesible desde ahí</td></tr>
<tr><td>CS1061</td><td><code>coche._neumaticos</code> desde otro proyecto</td><td>El miembro privado de otro ensamblado no se ve</td></tr>
<tr><td>CS8852</td><td><code>coche.Marca = "X"</code>: una propiedad <code>init</code> fuera de la construcción</td><td>El <code>modreq(IsExternalInit)</code></td></tr></table>
""")

# ---------------------------------------------------------------- 04 INTERFACES
DOCS["04-interfaces"] = dict(num="04", color="#1d5fa8", kicker="Interfaces a bajo nivel", title="Contratos en los metadatos",
 sub="Flags, mapa de interfaces, implementación explícita y despacho por stubs",
 lead="Para el CLR una interfaz es un tipo <b>abstracto sin campos</b> cuyos métodos son todos <code>virtual abstract</code>. Lo especial no está en la interfaz, sino en cómo cada clase la <b>conecta</b> con sus métodos y en cómo el runtime encuentra el método correcto cuando solo sabe que el objeto «es un IInspeccionable».",
 body="""
<h2><span>1</span>Cómo se ve una interfaz en metadatos</h2>
<pre><span class="file">metadatos · AutoShop.Store.dll</span>IInspeccionable   [Public, <span class="h">Interface, Abstract</span>]
  Inspeccionar    [Public, <span class="h">Virtual, NewSlot, Abstract</span>]

IRegistroInspeccion
  get_Item · set_Item · get_TotalObservaciones   [Public, Virtual, NewSlot, Abstract]</pre>
<p>Por eso <code>new IInspeccionable()</code> da el mismo error que una clase abstracta (<b>CS0144</b>): para el runtime lo es.</p>

<h2><span>2</span>Implementar = crear un método sellado</h2>
<table class="mono"><tr><th>Método</th><th>Flags</th><th>Por qué</th></tr>
<tr><td>Moto.Evaluar(bool, string)</td><td>Public, <b>Final, Virtual, NewSlot</b></td><td>implementación implícita de IEvaluable</td></tr>
<tr><td>Moto.get_EstaAprobado</td><td>Public, Final, Virtual, NewSlot</td><td>ídem, la propiedad de la interfaz</td></tr>
<tr><td>Moto.Evaluar(bool)</td><td>Public</td><td>sobrecarga normal, fuera del contrato</td></tr>
<tr><td>VehiculoMotorizado.Inspeccionar</td><td>Public, Virtual, NewSlot, <b>Abstract</b></td><td>acepta el contrato sin implementarlo</td></tr>
<tr><td>Moto.Inspeccionar</td><td>Public, Virtual</td><td>override de la ranura abstracta</td></tr></table>
<div class="box key"><h4>La lección</h4>En C#, <code>Moto.Evaluar(bool, string)</code> no lleva <code>virtual</code>. Pero el runtime necesita una entrada para el despacho por interfaz, así que el compilador lo marca como <code>virtual final</code>: virtual para el runtime, sellado para C#. Una derivada de Moto no puede sobrescribirlo. Si quieres que sí pueda, escríbelo como <code>public virtual</code>; entonces se pierde el <code>Final</code>.</div>
<p>El <b>mapa de interfaces</b> de cada tipo dice qué método cumple cada miembro del contrato. Leído con <code>Type.GetInterfaceMap</code>:</p>
<pre><span class="file">InterfaceMap</span>Camion   : IInspeccionable.Inspeccionar -&gt; Camion::Inspeccionar      <span class="c">// vía la ranura abstracta de VehiculoMotorizado</span>
Moto     : IEvaluable.Evaluar           -&gt; Moto::Evaluar
Cuadrado : IPieza.Area                  -&gt; Cuadrado::Area            <span class="c">// vía la ranura abstracta de Pieza</span>
Document : IImprimible.Ejecutar         -&gt; Document::<span class="h">AutoShop.Store.IImprimible.Ejecutar</span>
Document : IExportable.Ejecutar         -&gt; Document::<span class="h">AutoShop.Store.IExportable.Ejecutar</span></pre>

<h2><span>3</span>Implementación explícita: un método privado con nombre largo</h2>
<pre><span class="file">metadatos · Document</span>AutoShop.Store.IImprimible.Ejecutar   [<span class="h">Private</span>, Final, Virtual, NewSlot]
AutoShop.Store.IExportable.Ejecutar   [<span class="h">Private</span>, Final, Virtual, NewSlot]</pre>
<ul>
<li>El nombre incluye la interfaz completa para que los dos <code>Ejecutar</code> no choquen: en metadatos son dos métodos distintos.</li>
<li>Son <b>privados</b>: por eso <code>documento.Ejecutar()</code> no compila. La conexión con la interfaz la hace una tabla aparte (<code>MethodImpl</code>, la directiva <code>.override</code> en IL).</li>
<li>Por eso C# prohíbe poner <code>public</code> en una implementación explícita: <b>CS0106</b>.</li>
<li>La llamada <code>((IImprimible)documento).Ejecutar()</code> se compila como <code>callvirt IImprimible::Ejecutar()</code>. El cast no genera instrucción: el compilador ya sabe que Document implementa la interfaz.</li>
</ul>

<h2><span>4</span>Cómo se despacha una llamada por interfaz</h2>
<p>Con una clase, la ranura de un método es la misma en toda la jerarquía (doc. 02). Con una interfaz no: cada clase puede tener sus métodos en ranuras distintas. Por eso la llamada no indexa la vtable directamente:</p>
<pre><span class="file">JIT · Calls.CallInterface(IInspeccionable) · FullOpts · 36 bytes</span>movz/movk x11, #…        <span class="c">// x11 = dirección de una CELDA de indirección propia de este punto de llamada</span>
ldr     xip0, [x11]      <span class="c">// la celda apunta a un stub del runtime</span>
blr     xip0             <span class="c">// el stub averigua el tipo, resuelve el método y lo guarda en caché</span></pre>
<p>En CoreCLR este mecanismo se llama <b>Virtual Stub Dispatch</b>: la celda empieza apuntando a un stub genérico de búsqueda. Tras las primeras llamadas se reescribe para apuntar a un stub que compara la MethodTable con la del último tipo visto y salta directamente. Si pasan muchos tipos distintos, se usa una caché más general y más lenta.</p>
<p>Con PGO, el JIT puede incluso saltarse el stub. En la prueba solo llegaban motos:</p>
<pre><span class="file">JIT · Calls.CallInterface · Tier1 con PGO</span>ldr     x1, [x0]
cmp     x1, &lt;MethodTable de Moto&gt;
bne     STUB
blr     <span class="h">Moto:Inspeccionar()</span>      <span class="c">// llamada directa</span></pre>

<h2><span>5</span>Más allá de AutoShop</h2>
<ul>
<li><b>Métodos por defecto (C# 8):</b> un método de interfaz con cuerpo. El runtime lo usa si la clase no lo implementa. Requiere soporte del runtime (.NET Core 3.0+), no solo del compilador.</li>
<li><b>Miembros <code>static abstract</code> (C# 11):</b> permiten que una interfaz exija operadores o fábricas. Es la base de <i>generic math</i> (<code>INumber&lt;T&gt;</code>).</li>
<li><b>Structs e interfaces:</b> convertir un <code>struct</code> a su interfaz lo empaqueta (<i>boxing</i>: copia al heap). Los genéricos con restricción (<code>where T : IPieza</code>) lo evitan.</li>
</ul>

<h2><span>6</span>Errores del compilador relacionados</h2>
<table><tr><th>Código</th><th>Cuándo</th></tr>
<tr><td>CS0535</td><td>La clase no implementa un miembro de la interfaz</td></tr>
<tr><td>CS0106</td><td><code>public void IImprimible.Ejecutar()</code>: modificador en una implementación explícita</td></tr>
<tr><td>CS0539</td><td>Implementación explícita de un miembro que la interfaz no tiene</td></tr>
<tr><td>CS7036</td><td><code>e.Evaluar(true)</code> con <code>IEvaluable e</code>: la interfaz solo conoce <code>Evaluar(bool, string)</code></td></tr></table>
""")

# ---------------------------------------------------------------- 05 SEALED
DOCS["05-sealed"] = dict(num="05", color="#a3242f", kicker="sealed a bajo nivel", title="Cerrar la jerarquía",
 sub="Lo que cambia en metadatos, lo que NO cambia en el IL y lo que gana el JIT",
 lead="<code>sealed</code> es la palabra clave con el efecto de rendimiento más visible de todas. Lo curioso es que el compilador de C# casi no la usa: el IL de una llamada sobre <code>Coche</code> es idéntico con o sin <code>sealed</code>. Quien la aprovecha es el <b>JIT</b>.",
 body="""
<h2><span>1</span>En metadatos</h2>
<pre><span class="file">metadatos · AutoShop.Store.dll</span>Coche       [Public, <span class="h">Sealed</span>]          Cuadrado [Public, Sealed]     Rectangulo [Public, Sealed]
Camion.Arrancar   [Public, <span class="h">Final, Virtual</span>]           <span class="c">// sealed override: sin NewSlot, con Final</span>
Moto.Arrancar     [Public, Virtual]                  <span class="c">// override normal</span></pre>
<ul>
<li>Una clase <code>sealed</code> lleva el flag <code>Sealed</code>. El runtime rechaza cargar cualquier tipo que intente derivar de ella, aunque se haya compilado con otro lenguaje.</li>
<li><code>sealed override</code> se emite como <code>virtual final</code>. Es el mismo flag <code>Final</code> que tienen las implementaciones implícitas de interfaz (doc. 04).</li>
<li><code>sealed</code> sin <code>override</code> no tiene sentido (un método no virtual ya no se puede sobrescribir): <b>CS0238</b>.</li>
</ul>

<h2><span>2</span>El IL no cambia</h2>
<pre><span class="file">IL</span>CallVirtual(Vehiculo v)      → callvirt Vehiculo::Acelerar()
CallSealedClass(Coche c)     → callvirt Vehiculo::Acelerar()           <span class="c">// idéntico</span>
CallSealedOverride(Camion c) → callvirt VehiculoMotorizado::Arrancar() <span class="c">// apunta al método abstracto</span></pre>
<p>El compilador de C# siempre emite <code>callvirt</code> al método que introdujo la ranura. Toda la optimización ocurre después.</p>

<h2><span>3</span>Lo que hace el JIT con esa información</h2>
<div class="two">
<pre><span class="file">CallVirtual(Vehiculo) · 32 B</span>ldr  x1, [x0]
ldr  x1, [x1, #0x40]
ldr  x1, [x1, #0x30]
blr  x1     <span class="c">// salto indirecto</span></pre>
<pre><span class="file">CallSealedClass(Coche) · 52 B</span><span class="h">ldrsb wzr, [x0]</span>   <span class="c">// null check</span>
movz/movk x0, #…  <span class="c">// "Acelerando automóvil..."</span>
blr  <span class="h">Console.WriteLine</span></pre>
</div>
<p>Con la variable de tipo <code>Coche</code>, el JIT sabe que no puede existir ningún subtipo, así que:</p>
<ol>
<li><b>Desvirtualiza:</b> el método a ejecutar solo puede ser <code>Coche.Acelerar</code>. Las tres lecturas de la vtable desaparecen.</li>
<li><b>Inserta en línea:</b> <code>Coche.Acelerar</code> es pequeño, así que su cuerpo (llamar a <code>Console.WriteLine</code> con una cadena fija) se copia en el llamador.</li>
<li><b>Conserva la comprobación de null</b> con una lectura «tonta» (<code>ldrsb wzr, [x0]</code>: lee un byte del objeto y lo descarta en el registro cero). Si el objeto es <code>null</code>, esa lectura provoca el fallo que el runtime convierte en <code>NullReferenceException</code>. Es la herencia del <code>callvirt</code>.</li>
</ol>
<pre><span class="file">JIT · Calls.CallSealedOverride(Camion) · FullOpts · 40 bytes</span>movz/movk x1, #…            <span class="c">// dirección fija del código de Camion.Arrancar</span>
ldr     x1, [x1]
<span class="h">ldr     wzr, [x0]</span>           <span class="c">// null check</span>
blr     x1                  <span class="c">// llamada DIRECTA a Camion:Arrancar()</span></pre>
<p>Con <code>sealed override</code> también desvirtualiza: ninguna derivada de Camion puede cambiar <code>Arrancar</code>. Pero no lo inserta en línea: <code>Camion.Arrancar</code> tiene 142 bytes de IL (construye una cadena interpolada), demasiado para que al JIT le compense copiarlo.</p>
<div class="box exp"><h4>Más ventajas que no se ven aquí</h4><ul>
<li><b>Casts y <code>is</code> más baratos:</b> <code>obj is Coche</code> se reduce a comparar la MethodTable del objeto con la de Coche, sin recorrer la cadena de bases.</li>
<li><b>Arreglos:</b> guardar en un <code>Coche[]</code> no necesita la comprobación de covarianza que exige un arreglo de un tipo no sellado.</li>
<li><b>No depende del perfil:</b> la GDV (doc. 02) puede acertar o no; con <code>sealed</code> la llamada directa está garantizada desde la primera compilación optimizada.</li>
</ul></div>

<h2><span>4</span>Diseño: cuándo sellar</h2>
<ul>
<li><b>Quitar <code>sealed</code> no rompe nada</b>; añadirlo después rompe a quien ya heredaba. En una librería pública, empieza sellando.</li>
<li><b>Mocks:</b> Moq y NSubstitute crean subclases en tiempo de ejecución. No pueden con tipos sellados: prueba a través de interfaces.</li>
<li><b>El analizador CA1852</b> recomienda sellar, pero <b>solo tipos <code>internal</code></b>, porque solo con ellos puede saber que nadie fuera del ensamblado hereda. Todas las clases de AutoShop son <code>public</code>, así que nunca saltará aquí. (El PDF anterior sobre sealed lo daba por aplicable: no lo es.)</li>
<li><b>Abstracto y sellado se excluyen</b> (<b>CS0418</b>): uno exige heredar y el otro lo prohíbe. La única combinación válida es <code>static class</code>, que en IL es justamente <code>abstract sealed</code>: ni se instancia ni se hereda.</li>
</ul>

<h2><span>5</span>Errores del compilador relacionados</h2>
<table><tr><th>Código</th><th>Cuándo</th></tr>
<tr><td>CS0509</td><td><code>class Deportivo : Coche</code></td></tr>
<tr><td>CS0239</td><td>Sobrescribir <code>Camion.Arrancar()</code>, que es <code>sealed override</code></td></tr>
<tr><td>CS0238</td><td><code>sealed</code> en un método que no es <code>override</code></td></tr>
<tr><td>CS0418</td><td><code>abstract sealed class</code></td></tr></table>
""")

# ---------------------------------------------------------------- 06 SOBRECARGA
DOCS["06-sobrecarga"] = dict(num="06", color="#b3830f", kicker="Sobrecarga a bajo nivel", title="Una decisión que se toma al compilar",
 sub="Tokens en el IL, params, parámetros opcionales y reglas de resolución",
 lead="La sobrecarga no existe en ejecución. El compilador elige un método y escribe en el IL un <b>token</b>: una referencia fija a una firma concreta. Después nadie vuelve a decidir. Todo lo de este documento ocurre antes de que el programa arranque.",
 body="""
<h2><span>1</span>La prueba: tokens fijos</h2>
<pre><span class="file">IL · CallOverloads(Test t, Moto m) { Vehiculo v = m; t.Revisar(v); t.Revisar(m); t.Revisar((string?)null); }</span>IL_0000: ldarg.1
IL_0001: stloc.0                              <span class="c">// v = m: no genera conversión, es el mismo puntero</span>
IL_0002: ldarg.0 · ldloc.0
IL_0004: callvirt <span class="h">Test::Revisar(Vehiculo)</span>      <span class="c">// decidido por el tipo DECLARADO de v</span>
IL_0009: ldarg.0 · ldarg.1
IL_000b: callvirt <span class="h">Test::Revisar(Moto)</span>
IL_0010: ldarg.0
IL_0011: <span class="h">ldnull</span>                               <span class="c">// el cast (string?) no deja rastro: solo sirvió para elegir</span>
IL_0012: callvirt <span class="h">Test::Revisar(String)</span></pre>
<p><code>v</code> y <code>m</code> son el mismo objeto, pero las llamadas apuntan a métodos distintos. El cast <code>(string?)null</code> no genera ninguna instrucción: existe solo para el compilador.</p>

<h2><span>2</span>La firma para C# y para el CLR</h2>
<ul>
<li><b>Para C#</b>, la firma que distingue sobrecargas es: nombre + número, tipos, orden y modo (<code>ref</code>/<code>out</code>/<code>in</code>) de los parámetros. El retorno no cuenta: <b>CS0111</b>.</li>
<li><b>Para el CLR</b>, la firma de un método en metadatos <b>sí incluye el tipo de retorno</b>. Un ensamblado escrito en IL a mano puede tener dos métodos que solo difieran en el retorno. C# lo prohíbe porque no sabría cuál elegir en <code>var x = M();</code>.</li>
<li><code>ref</code> y <code>out</code> son el mismo tipo para el CLR (un puntero gestionado, <code>T&amp;</code>). <code>out</code> es solo un atributo: por eso dos sobrecargas que difieren solo en <code>ref</code>/<code>out</code> dan <b>CS0663</b>.</li>
</ul>

<h2><span>3</span>params: lo que de verdad se ejecuta</h2>
<pre><span class="file">IL · registro.Agregar("B", "C", "D")</span>ldarg.0
ldc.i4.3
<span class="h">newarr    String</span>        <span class="c">// arreglo nuevo en el heap, en CADA llamada</span>
dup · ldc.i4.0 · ldstr "B" · stelem.ref
dup · ldc.i4.1 · ldstr "C" · stelem.ref
dup · ldc.i4.2 · ldstr "D" · stelem.ref
callvirt  RegistroInspeccion::Agregar(String[])</pre>
<p><b>Medido: 88 bytes reservados por llamada.</b> 48 del arreglo (cabecera 8 + MethodTable 8 + longitud 8 + 3 referencias × 8) y 40 de la cadena <code>"B, C, D"</code> que crea <code>string.Join</code>.</p>
<pre><span class="file">IL · registro.Agregar()  — sin argumentos</span>ldarg.0
call      <span class="h">Array::Empty&lt;String&gt;()</span>   <span class="c">// no reserva memoria: arreglo vacío compartido</span>
callvirt  RegistroInspeccion::Agregar(String[])</pre>
<p>Para cero argumentos el compilador usa <code>Array.Empty&lt;string&gt;()</code>, un arreglo único compartido. No reserva memoria, pero en AutoShop termina en <code>Agregar("")</code> y lanza <code>ArgumentException</code>.</p>
<ul><li>El parámetro lleva <code>[ParamArray]</code> en metadatos: así sabe el compilador que puede usar la forma expandida.</li>
<li>Para evitar la reserva: <code>params ReadOnlySpan&lt;string&gt;</code> (C# 13). El compilador pone los argumentos en la pila en lugar del heap.</li></ul>

<h2><span>4</span>Parámetros opcionales: el valor viaja al llamador</h2>
<pre><span class="file">IL · CallOptional() { Opt(); }   con   void Opt(string obs = "Sin observaciones")</span><span class="h">ldstr   "Sin observaciones"</span>     <span class="c">// el literal está en el código de QUIEN LLAMA</span>
call    Calls::Opt(String)</pre>
<p>El valor por defecto se guarda en los metadatos del parámetro (<code>[opt]</code> + una constante), pero el compilador lo <b>copia en cada llamada</b>. Si una librería cambia el valor por defecto, los programas compilados contra la versión anterior siguen pasando el valor viejo hasta que se recompilan. Con una sobrecarga (<code>Evaluar(bool)</code> llamando a <code>Evaluar(bool, string)</code>), el valor vive dentro de la librería:</p>
<pre><span class="file">IL · Moto::Evaluar(Boolean)</span>ldarg.0 · ldarg.1
ldstr   "Evaluación realizada"      <span class="c">// el valor está DENTRO de Moto</span>
call    Moto::Evaluar(Boolean, String)</pre>

<h2><span>5</span>Cómo elige el compilador</h2>
<ol>
<li><b>Búsqueda de miembros:</b> se reúnen los métodos con ese nombre, <b>empezando por el tipo más derivado</b>. Si alguno de la derivada es aplicable, los de la base ni se consideran. <code>new Moto().Cargar(5)</code> elegiría un <code>Cargar(double)</code> de Moto antes que un <code>Cargar(int)</code> de Vehiculo.</li>
<li><b>Aplicables:</b> los que aceptan los argumentos, en forma normal o expandida (<code>params</code>). Si no queda ninguno: <b>CS1501</b> (cantidad) o <b>CS1503</b> (tipo).</li>
<li><b>Mejor miembro:</b> gana el que tiene <b>mejores conversiones</b> en cada argumento (identidad &gt; implícita a un tipo más específico &gt; otras).</li>
<li><b>Desempates:</b> solo si las conversiones empatan. Entre ellos: no genérico antes que genérico, y <b>forma normal antes que expandida</b>. Por eso <code>Agregar("A")</code> elige <code>Agregar(string)</code>: las dos aceptan un <code>string</code> con conversión idéntica, y el desempate favorece la que no necesita crear un arreglo.</li>
<li>Si sigue habiendo empate: <b>CS0121</b>.</li>
</ol>
<div class="box warn"><h4>Corrección al PDF anterior</h4><code>sobrecarga-de-metodos.pdf</code> ponía «forma normal antes que expandida» como <i>primera</i> regla. Es un desempate: primero se comparan las conversiones. Con <code>Mostrar(long)</code> y <code>Mostrar(params int[])</code>, <code>Mostrar(5)</code> elige la de <code>params</code>, porque <code>int → int</code> (identidad) es mejor conversión que <code>int → long</code>.</div>

<h2><span>6</span>Detalles del IL que vienen de la sobrecarga</h2>
<ul>
<li><b>Literales decimal:</b> <code>30m</code> se compila como <code>newobj Decimal::.ctor(Int32)</code>: el compilador eligió la sobrecarga del constructor de decimal que toma un <code>int</code>.</li>
<li><b>Cadenas interpoladas:</b> <code>$"…{Cilindrada}…"</code> no llama a <code>string.Format</code>. Usa <code>DefaultInterpolatedStringHandler</code>, y para cada hueco el compilador elige la sobrecarga de <code>AppendFormatted</code> según el tipo (<code>int</code>, <code>decimal</code>, <code>string</code>). Así evita el <i>boxing</i>.</li>
</ul>

<h2><span>7</span>Errores del compilador relacionados</h2>
<table><tr><th>Código</th><th>Cuándo</th></tr>
<tr><td>CS0111</td><td>Dos métodos con los mismos parámetros (aunque cambie el retorno)</td></tr>
<tr><td>CS0663</td><td>Sobrecargas que solo difieren en <code>ref</code> / <code>out</code></td></tr>
<tr><td>CS1501</td><td>Ninguna sobrecarga toma ese número de argumentos: <code>t.Revisar(1, 2)</code></td></tr>
<tr><td>CS1503</td><td>Un argumento no se puede convertir: <code>t.Revisar(5)</code></td></tr>
<tr><td>CS0121</td><td>Llamada ambigua: <code>t.Revisar(null!)</code> entre <code>Moto</code> y <code>string?</code></td></tr>
<tr><td>CS7036</td><td>Falta un argumento obligatorio de la única sobrecarga visible</td></tr></table>
""")

# ---------------------------------------------------------------- 07 ABSTRACT
DOCS["07-clases-abstractas"] = dict(num="07", color="#0f6f8f", kicker="Clases abstractas a bajo nivel", title="Ranuras sin código",
 sub="Flags, ranuras vacías en la vtable, el método plantilla en IL y qué impide crearlas",
 lead="Una clase abstracta es una clase normal con dos marcas en sus metadatos: el tipo lleva <code>Abstract</code>, y algunos métodos lo llevan también y <b>no tienen cuerpo</b>. Todo lo demás (campos, constructores, vtable) funciona igual que en cualquier clase.",
 body="""
<h2><span>1</span>En metadatos</h2>
<pre><span class="file">metadatos · AutoShop.Store.dll</span>Vehiculo             [Public, <span class="h">Abstract</span>]
  .ctor ×2           [<span class="h">Family</span>]                              <span class="c">// protected</span>
  get_Tipo           [Public, Virtual, NewSlot, <span class="h">Abstract</span>]
  DetalleEspecifico  [<span class="h">Family</span>, Virtual, NewSlot, Abstract]     <span class="c">// protected abstract</span>
  Acelerar()         [Public, Virtual, NewSlot]              <span class="c">// virtual: tiene cuerpo</span>
  MostrarInformacion [Public]                                <span class="c">// concreto, no virtual</span>
VehiculoMotorizado   [Public, Abstract]
  Arrancar           [Public, Virtual, NewSlot, Abstract]    <span class="c">// sin cuerpo: RVA = 0</span>
Pieza                [Public, Abstract]
  ValidarMedida      [<span class="h">Family, Static</span>]                      <span class="c">// protected static</span></pre>
<ul>
<li>Un método <code>abstract</code> no tiene IL: su entrada en metadatos tiene la dirección de código (RVA) a cero. Al pedirle el cuerpo por reflexión, <code>GetMethodBody()</code> devuelve <code>null</code>.</li>
<li>Siempre es <code>Virtual | NewSlot</code>: crea una ranura en la vtable que alguna derivada tendrá que rellenar.</li>
<li>Una interfaz tiene exactamente estos mismos flags (doc. 04). La diferencia es que una clase abstracta puede tener además campos, constructores y métodos con cuerpo.</li>
</ul>

<h2><span>2</span>Qué impide crear una</h2>
<table><tr><th>Intento</th><th>Resultado</th><th>Quién lo impide</th></tr>
<tr><td><code>new Vehiculo()</code></td><td><b>CS0144</b></td><td>el compilador, al ver el flag <code>Abstract</code></td></tr>
<tr><td><code>Activator.CreateInstance(typeof(Vehiculo), true)</code></td><td><b>MissingMethodException</b>: «Cannot create an abstract class»</td><td>el runtime</td></tr>
<tr><td><code>RuntimeHelpers.GetUninitializedObject(typeof(Vehiculo))</code></td><td><b>MemberAccessException</b></td><td>el runtime, incluso sin pasar por el constructor</td></tr></table>
<p>Medido en tu proyecto. Tiene sentido: si existiera un objeto <code>Vehiculo</code>, su vtable tendría ranuras (<code>get_Tipo</code>, <code>DetalleEspecifico</code>) sin código al que saltar.</p>

<h2><span>3</span>Llamar a un abstracto cuesta lo mismo que a un virtual</h2>
<pre><span class="file">JIT · Calls.CallAbstract(VehiculoMotorizado) · FullOpts · 32 bytes</span>ldr     x1, [x0]            <span class="c">// MethodTable* del objeto real (un Camion)</span>
ldr     x1, [x1, #0x40]     <span class="c">// primer bloque de la vtable</span>
ldr     x1, [x1, <span class="h">#0x38</span>]     <span class="c">// ranura 7: Arrancar, creada por VehiculoMotorizado</span>
blr     x1</pre>
<p>Byte a byte igual que la llamada virtual a <code>Acelerar</code> (ranura 6, <code>#0x30</code>). Para el código máquina, <code>abstract</code> es <code>virtual</code> sin implementación por defecto; la diferencia está en las reglas del compilador, no en el coste.</p>
<div class="two">
<div class="box exp"><h4>Ranuras de Vehiculo</h4>4 de Object · <b>4 get_Tipo</b> · <b>5 DetalleEspecifico</b> · 6 Acelerar. En la MethodTable de Vehiculo, la 4 y la 5 no tienen código propio. En la de Camion, las rellena su <code>override</code>.</div>
<div class="box exp"><h4>Ranuras de VehiculoMotorizado</h4>Hereda las 0–6 y añade <b>7 Arrancar</b> y <b>8 Inspeccionar</b>, las dos abstractas. Una clase solo puede ser concreta si todas sus ranuras tienen código: si no, <b>CS0534</b>.</div>
</div>

<h2><span>4</span>El método plantilla en IL</h2>
<pre><span class="file">IL · Vehiculo::MostrarInformacion()  (extracto)</span>ldloca.s 0 · ldc.i4.s 25 · ldc.i4.6
call     DefaultInterpolatedStringHandler::.ctor(Int32, Int32)  <span class="c">// 25 caracteres fijos, 6 huecos</span>
ldarg.0
<span class="h">callvirt Vehiculo::get_Tipo()</span>                                <span class="c">// hueco abstracto → despacho</span>
call     …AppendFormatted(String)
ldarg.0
<span class="h">call     Vehiculo::get_Marca()</span>                               <span class="c">// no virtual sobre this → call directo</span>
…
ldarg.0
<span class="h">callvirt Vehiculo::DetalleEspecifico()</span>                       <span class="c">// hueco abstracto protegido → despacho</span>
call     …AppendFormatted(String)
call     DefaultInterpolatedStringHandler::ToStringAndClear()</pre>
<p>El IL muestra el patrón tal cual: el <b>esqueleto</b> son llamadas directas (<code>call</code>) y los <b>huecos</b> son despachos (<code>callvirt</code>). Las llamadas sobre <code>this</code> que no son virtuales usan <code>call</code>, porque <code>this</code> nunca es <code>null</code>.</p>

<h2><span>5</span>Abstracta que implementa una interfaz</h2>
<pre><span class="file">InterfaceMap</span>Cuadrado : IPieza.Area -&gt; Cuadrado::Area
Camion   : IInspeccionable.Inspeccionar -&gt; Camion::Inspeccionar</pre>
<p><code>Pieza</code> declara <code>Area()</code> como <code>Public, Virtual, NewSlot, Abstract</code>. Ese método cumple el contrato de <code>IPieza</code> (el mapa de interfaces de Pieza apunta a su ranura abstracta), y cada figura rellena la ranura con su <code>override</code>. Una llamada por interfaz acaba así en el método de la figura concreta, pasando por la ranura de la clase abstracta.</p>

<h2><span>6</span>Abstracta frente a interfaz, a bajo nivel</h2>
<table><tr><th></th><th>Clase abstracta</th><th>Interfaz</th></tr>
<tr><td>Despacho</td><td>ranura fija en la vtable: 3 lecturas</td><td>celda + stub del runtime (doc. 04)</td></tr>
<tr><td>Estado</td><td>campos con offsets fijos en todos los derivados</td><td>ninguno: no puede reservar offsets, porque cada clase tiene su propia disposición</td></tr>
<tr><td>Constructor</td><td>sí: <code>.ctor</code> con <code>Family</code></td><td>no existe <code>.ctor</code> de instancia</td></tr>
<tr><td>Cuántas</td><td>una (una sola disposición de campos)</td><td>muchas (sin campos no hay conflicto)</td></tr></table>
<p>La última fila es la razón de fondo de toda la herencia en .NET: <b>puedes heredar comportamiento de muchos sitios, pero estado solo de uno</b>.</p>

<h2><span>7</span>Laboratorio de errores</h2>
<table><tr><th>Código</th><th>Caso (Program.cs:185-246)</th><th>Regla de metadatos que protege</th></tr>
<tr><td>CS0144</td><td><code>new Vehiculo()</code></td><td>el tipo tiene <code>Abstract</code></td></tr>
<tr><td>CS0534</td><td>Patinete sin <code>Arrancar()</code></td><td>una clase concreta no puede tener ranuras sin código</td></tr>
<tr><td>CS0507</td><td><code>public override</code> de un <code>protected</code></td><td>el override debe conservar <code>Family</code></td></tr>
<tr><td>CS0418</td><td><code>abstract sealed class</code></td><td>(en C#; en IL es lo que genera <code>static class</code>)</td></tr>
<tr><td>CS0513</td><td>método abstracto en clase concreta</td><td>un tipo instanciable no puede tener métodos sin RVA</td></tr>
<tr><td>CS0500</td><td>método abstracto con cuerpo</td><td>abstract significa RVA = 0</td></tr></table>
""")

only = sys.argv[1:] or list(DOCS)
for slug in only:
    d = DOCS[slug]
    html = page(d["num"], d["color"], d["kicker"], d["title"], d["sub"], d["lead"], d["body"], slug, d.get("commit", "27585df"))
    src = HERE / f"{slug}.html"; src.write_text(html, encoding="utf-8")
    pdf = OUT / f"{slug}.pdf"
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", f"file://{src}"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    from pypdf import PdfReader
    print(slug, len(PdfReader(str(pdf)).pages), "páginas")
