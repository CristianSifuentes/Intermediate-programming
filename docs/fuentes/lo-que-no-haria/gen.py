# Genera docs/lo-que-no-haria.pdf.  Uso: python3 docs/fuentes/lo-que-no-haria/gen.py
# OUTPDF=/otra/ruta.pdf cambia dónde se escribe el PDF.
import html, os, pathlib, re, subprocess, tempfile

OUT = pathlib.Path(os.environ.get("OUTPDF", pathlib.Path(__file__).resolve().parents[2] / "lo-que-no-haria.pdf"))
HERE = pathlib.Path(tempfile.mkdtemp(prefix="lo-que-no-haria-"))   # HTML intermedio, fuera del repositorio
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@page { size: A4; margin: 15mm 15mm 16mm; }
:root{--ink:#14213d;--paper:#fff;--line:#d9d4c7;--muted:#6b6f7b;--code:#0f1729;--bad:#a3242f;--good:#1f7a5a;--disc:#b3830f;--lab:#5b5f97;--res:#2a7f8f}
*{box-sizing:border-box}
html,body{margin:0;background:var(--paper);color:var(--ink);font-family:"Avenir Next","Helvetica Neue",Helvetica,Arial,sans-serif;
  font-size:9.4pt;line-height:1.5;-webkit-print-color-adjust:exact;print-color-adjust:exact}
code{font-family:"SF Mono",Menlo,Consolas,monospace;font-size:7.9pt;background:#efece3;padding:.15mm .9mm;border-radius:.8mm}
pre{background:var(--code);color:#e6e9f2;border-radius:1.6mm;padding:3mm 3.4mm;margin:0;font-size:7.2pt;line-height:1.42;
  white-space:pre-wrap;font-family:"SF Mono",Menlo,Consolas,monospace}
pre code{background:none;padding:0;font-size:inherit}
pre .c{color:#7d879c;font-style:italic} pre .x{color:#ff8f8f} pre .ok{color:#9be28a}
pre.out{background:#f3f1ea;color:#14213d;border-left:1mm solid var(--c);font-size:7.1pt}
pre.out b{color:var(--bad)}
pre.asm{font-size:7pt}

/* ---------- portada ---------- */
.cover{height:265mm;display:flex;flex-direction:column;break-after:page;position:relative}
.cover .grid{position:absolute;inset:0;background-image:linear-gradient(#e9eef6 .25mm,transparent .25mm),linear-gradient(90deg,#e9eef6 .25mm,transparent .25mm);
  background-size:8mm 8mm;opacity:.75;z-index:0}
.cover > *{position:relative;z-index:1}
.cover .kick{font-size:7.6pt;letter-spacing:.34em;text-transform:uppercase;color:var(--bad);margin-top:10mm}
.cover h1{font-family:"Didot","Bodoni 72",Georgia,serif;font-weight:400;font-size:52pt;line-height:.95;margin:4mm 0 3mm}
.cover h1 em{font-style:italic;color:var(--bad)}
.cover .sub{font-size:11.5pt;color:var(--muted);max-width:150mm}
.stamp{display:inline-block;border:.6mm solid var(--bad);color:var(--bad);padding:1.2mm 3mm;font-size:7.4pt;letter-spacing:.28em;
  text-transform:uppercase;transform:rotate(-4deg);margin:7mm 0 0;font-weight:600;background:#fff}
.big{display:grid;grid-template-columns:repeat(5,1fr);gap:3mm;margin:8mm 0 6mm}
.big div{background:#fff;border:.3mm solid var(--line);border-radius:2mm;padding:3mm 3.4mm}
.big b{display:block;font-family:"Didot","Bodoni 72",Georgia,serif;font-size:25pt;font-weight:400;line-height:1}
.big span{font-size:7.6pt;color:var(--muted);letter-spacing:.06em}
.big .r b{color:var(--bad)} .big .g b{color:var(--good)} .big .y b{color:var(--disc)} .big .l b{color:var(--lab)} .big .s b{color:var(--res)}
.how{display:grid;grid-template-columns:1fr 1fr;gap:4mm;background:#fff;border:.3mm solid var(--line);border-radius:2mm;padding:4mm 5mm;font-size:8.6pt}
.how h4{margin:0 0 1.5mm;font-size:7pt;letter-spacing:.22em;text-transform:uppercase;color:var(--muted)}
.how ul{margin:0;padding-left:4mm} .how li{margin-bottom:1mm}
.cover .foot{margin-top:auto;font-size:7.4pt;color:var(--muted);border-top:.3mm solid var(--line);padding-top:2mm;display:flex;justify-content:space-between}

/* ---------- top 5 + marcador ---------- */
h2.sec{font-family:"Didot","Bodoni 72",Georgia,serif;font-weight:400;font-size:22pt;margin:0 0 1mm}
.secsub{color:var(--muted);margin:0 0 4mm;font-size:9pt}
.top{counter-reset:t;margin:0 0 6mm;padding:0;list-style:none}
.top li{display:grid;grid-template-columns:11mm 1fr 44mm;gap:3mm;align-items:start;border-bottom:.25mm solid var(--line);padding:2.4mm 0;break-inside:avoid}
.top li::before{counter-increment:t;content:counter(t);font-family:"Didot","Bodoni 72",Georgia,serif;font-size:24pt;line-height:.9;color:var(--bad)}
.top .w{overflow-wrap:anywhere;font-size:7.4pt;color:var(--muted);text-align:right;font-family:"SF Mono",Menlo,monospace}
.top b.t{display:block;font-size:9.8pt}
table{width:100%;border-collapse:collapse;font-size:8.2pt;break-inside:avoid}
th{text-align:left;font-size:6.6pt;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);font-weight:600;border-bottom:.4mm solid var(--ink);padding:1.2mm 1.6mm}
td{border-bottom:.25mm solid var(--line);padding:1.25mm 1.6mm;vertical-align:top}
td.n{text-align:center;font-family:"SF Mono",Menlo,monospace;font-size:8pt}
.dot{display:inline-block;width:2.4mm;height:2.4mm;border-radius:50%;background:var(--c);margin-right:1.6mm;vertical-align:-.2mm}
.bar{display:flex;height:3mm;border-radius:1mm;overflow:hidden;min-width:30mm}
.bar i{display:block}
.pagebreak{break-after:page}

/* ---------- cabecera de concepto ---------- */
.head{break-inside:avoid}
section.c{margin-top:7mm}
.concept{display:flex;align-items:flex-end;gap:5mm;border-bottom:.7mm solid var(--ink);padding-bottom:2.6mm;margin:0 0 3.5mm;break-after:avoid}
.concept .num{font-family:"Didot","Bodoni 72",Georgia,serif;font-size:46pt;line-height:.78;color:var(--c)}
.concept .k{font-size:6.8pt;letter-spacing:.3em;text-transform:uppercase;color:var(--c)}
.concept h2{font-family:"Didot","Bodoni 72",Georgia,serif;font-weight:400;font-size:21pt;line-height:1.05;margin:.6mm 0 0}
.concept .tally{margin-left:auto;font-size:7.2pt;color:var(--muted);text-align:right;line-height:1.45;white-space:nowrap;min-width:30mm}
.intro{font-size:9.2pt;border-left:1.1mm solid var(--c);padding:.6mm 0 .6mm 3.4mm;margin:0 0 4mm}

/* ---------- tarjeta de regla ---------- */
.rule{border:.3mm solid var(--line);border-radius:2.2mm;padding:3.2mm 3.8mm 3.4mm;margin:0 0 4mm;break-inside:avoid;background:#fff;position:relative}
.rule::before{content:"";position:absolute;left:0;top:3mm;bottom:3mm;width:.9mm;background:var(--c);border-radius:0 .6mm .6mm 0}
.rh{display:flex;gap:3mm;align-items:baseline;margin-bottom:2.2mm}
.rid{font-family:"SF Mono",Menlo,monospace;font-size:7.4pt;color:var(--c);font-weight:700;min-width:7mm}
.rh h3{margin:0;font-size:10.4pt;line-height:1.25;flex:1}
.badge{font-size:6.4pt;letter-spacing:.12em;text-transform:uppercase;font-weight:700;padding:.7mm 2mm;border-radius:1mm;white-space:nowrap;color:#fff}
.badge.inc{background:var(--bad)} .badge.ok{background:var(--good)} .badge.disc{background:var(--disc)} .badge.lab{background:var(--lab)} .badge.res{background:var(--res)}
.where{font-family:"SF Mono",Menlo,monospace;font-size:6.9pt;color:var(--muted);margin:-1.2mm 0 2.2mm 10mm}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:2.6mm;margin-bottom:2.2mm}
.pair.one{grid-template-columns:1fr;gap:1.8mm}
.lbl{font-size:6.3pt;letter-spacing:.2em;text-transform:uppercase;font-weight:700;margin:0 0 .9mm}
.lbl.bad{color:var(--bad)} .lbl.good{color:var(--good)} .lbl.ev{color:var(--c)}
.why{margin:2mm 0 0;font-size:8.5pt}
.why b{color:var(--c)}
.note{font-size:8.3pt;margin:1.6mm 0 0;color:#3b4252}

/* ---------- plan ---------- */
.sev{font-size:6.4pt;font-weight:700;letter-spacing:.1em;text-transform:uppercase;padding:.5mm 1.6mm;border-radius:.8mm;color:#fff}
.sev.a{background:var(--bad)} .sev.m{background:var(--disc)} .sev.b{background:#8a8f99}
.src{font-size:7.6pt;color:var(--muted);border-top:.3mm solid var(--line);padding-top:2.4mm;margin-top:5mm}
"""

def esc(s):
    return html.escape(s, quote=False)

def code(s):
    out = []
    for line in s.strip("\n").split("\n"):
        e = esc(line)
        m = re.search(r"(//.*)$", e)
        if m:
            com = m.group(1)
            cls = "c"
            if "❌" in com: cls = "x"
            elif "✅" in com: cls = "ok"
            e = e[:m.start()] + f'<span class="{cls}">{com}</span>'
        out.append(e)
    return "<pre><code>" + "\n".join(out) + "</code></pre>"

def outp(s):
    e = esc(s.strip("\n"))
    e = re.sub(r"⟨(.*?)⟩", r"<b>\1</b>", e)
    return f'<pre class="out">{e}</pre>'

BADGE = {"inc": "Incumple", "res": "Resuelto", "disc": "Discutible", "lab": "A propósito · laboratorio", "ok": "Cumple"}
ANTES, AHORA = "Antes · 1.ª edición (7b934f8)", "Ahora"

def rule(rid, title, status, where, bad, good, evidence=None, why="", note="", bad_lbl="Lo que no haría", good_lbl="En su lugar"):
    pair = ""
    longest = max((len(l) for blk in (bad, good) if blk for l in blk.strip("\n").split("\n")), default=0)
    if bad and good and longest > 50:
        pair = f'<div class="pair one"><div><div class="lbl bad">{bad_lbl}</div>{code(bad)}</div><div><div class="lbl good">{good_lbl}</div>{code(good)}</div></div>'
    elif bad and good:
        pair = f'<div class="pair"><div><div class="lbl bad">{bad_lbl}</div>{code(bad)}</div><div><div class="lbl good">{good_lbl}</div>{code(good)}</div></div>'
    elif bad:
        pair = f'<div class="pair one"><div><div class="lbl bad">{bad_lbl}</div>{code(bad)}</div></div>'
    elif good:
        pair = f'<div class="pair one"><div><div class="lbl good">{good_lbl}</div>{code(good)}</div></div>'
    ev = f'<div class="lbl ev">Comprobado en AutoShop · salida real</div>{outp(evidence)}' if evidence else ""
    w = f'<p class="why"><b>Por debajo.</b> {why}</p>' if why else ""
    n = f'<p class="note">{note}</p>' if note else ""
    return dict(status=status, html=f"""<div class="rule"><div class="rh"><span class="rid">{rid}</span><h3>{title}</h3><span class="badge {status}">{BADGE[status]}</span></div>
<div class="where">{where}</div>{pair}{ev}{w}{n}</div>""", rid=rid, title=title, where=where)

C = []   # conceptos

def concept(num, color, kicker, title, intro, rules, brk=True):
    C.append(dict(num=num, color=color, kicker=kicker, title=title, intro=intro, rules=rules, brk=brk))

# =====================================================================  01 HERENCIA
concept("01", "#c2562f", "Herencia", "Lo que hereda la derivada, incluso lo que no quiere",
"Al heredar, la derivada recibe <b>todo</b> lo público de la base, también lo que rompe sus reglas. No se puede quitar ni hacer más privado. Por eso los errores de diseño de <code>Vehiculo</code> los acaban pagando <code>Camion</code> y <code>Coche</code>.",
[
rule("H1", "No dejes en la base un setter público de un dato que una derivada calcula", "res",
 "Vehiculo.cs:74 · public int NumeroRuedas { get; protected set; } — Camion.cs:20 lo calcula a partir de los ejes",
"""// Vehiculo
public int NumeroRuedas { get; set; }

var camion = new Camion("Volvo", "FH16", 120m, 750m,
                        "Diésel", 18000m, 3);
camion.NumeroRuedas = 3;        // ❌ compilaba""",
"""// Vehiculo: desde fuera, solo lectura
public int NumeroRuedas { get; protected set; }

camion.NumeroRuedas = 3;        // ✅ CS0272 al compilar
// Queda: Triciclo.AsignarRuedas() (Triciclo.cs:29)
// sobra, y una derivada de Camion aún puede.""",
"""camion.NumeroRuedas = 3   → error CS0272: el descriptor de acceso set es inaccesible
class CamionX : Camion { … NumeroRuedas = 3; }
                          → [Camión] Volvo FH16 · 120 km/h · ⟨3 ruedas · 3 ejes⟩, 750 hp""",
"<code>protected set</code> cierra la puerta a <code>AutoShop.App</code> y a cualquier otro ensamblado: el accesor sigue existiendo, pero el compilador solo deja llamarlo desde la jerarquía. Lo que no cierra es la propia jerarquía: <code>set_NumeroRuedas</code> sigue siendo un método no virtual de <code>Vehiculo</code>, accesible desde <b>cualquier</b> derivada, y como <code>Camion</code> no es <code>sealed</code> (S1) una clase que herede de él puede volver a ponerle 3 ruedas. El cierre completo es <code>{ get; }</code> en la base y sellar <code>Camion</code>.",
bad_lbl=ANTES, good_lbl=AHORA),
rule("H2", "No ofrezcas un constructor por defecto que crea objetos inválidos", "inc",
 "Coche.cs:13 · Coche() : this(\"\", \"\", 0m, 4, 100m, \"Gasolina\", \"\") — usado en Program.cs:78 con un inicializador",
"""Coche coche2 = new Coche       // velocidad máxima 0
{
    Marca = "Audi", Modelo = "A4", Traccion = "Delantera",
};
coche2.VelocidadActual = 100m;
coche2.Acelerar(50m);""",
"""// Sin Coche(): o el objeto nace completo o no nace.
Coche audi = new("Audi", "A4", 240m, 4,
                 150m, "Gasolina", "Delantera");

// Y el setter rechaza también el 0
// (hoy solo los negativos, Vehiculo.cs:33):
ArgumentOutOfRangeException.ThrowIfNegativeOrZero(value);""",
"""VelocidadActual = 100 → ⟨0⟩
Acelerar(50)          → ⟨0⟩
MostrarInformacion()  → [Coche] Audi A4 · ⟨0 km/h⟩ · 4 ruedas · tracción Delantera""",
"Desde que <code>Marca</code> y <code>Modelo</code> son <code>init</code>, <code>Coche()</code> se usa con un inicializador. Parece un objeto completo, pero <code>VelocidadMaxima</code> no está en él y vale 0, así que el setter de <code>VelocidadActual</code> recorta cualquier valor a 0 <b>sin avisar</b>. El setter de <code>VelocidadMaxima</code> rechaza negativos, pero deja pasar el 0 a propósito, y su comentario dice que es para que <code>Coche()</code> funcione: la regla se relajó para sostener el constructor. Si quieres sintaxis de inicializador, usa miembros <code>required</code> (C# 11): el compilador obliga a darles valor (CS9035)."),
rule("H3", "No llames a miembros virtuales o abstractos desde el constructor de la base", "ok",
 "Vehiculo.cs:86-102 · los constructores no llaman a Tipo, DetalleEspecifico ni Acelerar ✓",
"""abstract class Base
{
    protected Base() => Console.WriteLine(Describir());
    protected abstract string Describir();
}
sealed class Hija : Base
{
    private readonly string _ini = "inicializador";
    private readonly string _dato;            // no nullable
    public Hija(string d) { _dato = d; }
    protected override string Describir()
        => $"_ini={_ini}, _dato={_dato ?? "null"}";
}""", None,
"""new Hija("valor del constructor")
Base llama a virtual: '_ini=inicializador, ⟨_dato=null⟩'""",
"El puntero a la MethodTable se escribe al reservar la memoria (<code>newobj</code>), <b>antes</b> de ejecutar ningún constructor. Por eso, desde el constructor de la base, <code>callvirt</code> ya salta al override de la hija. Según el orden del IL (doc. 01 de bajo nivel), los inicializadores de campo de la hija ya se ejecutaron, pero el cuerpo de su constructor todavía no: <code>_dato</code> vale <code>null</code> aunque esté declarado <code>string</code> y el compilador <b>no avisa</b>. Tu <code>MostrarInformacion()</code> es el método plantilla correcto porque se llama <i>después</i> de construir el objeto."),
rule("H4", "No heredes solo para reutilizar un par de propiedades", "ok",
 "Triciclo.cs:13 · Mixto se eliminó: solo aportaba TipoCombustible ✓",
"""class Mixto : Vehiculo { public string TipoCombustible ... }
class Triciclo : Mixto { ... }   // ¿un triciclo "es un" mixto?""",
"""// El dato vive donde tiene sentido: todo lo que tiene motor.
abstract class VehiculoMotorizado : Vehiculo
{
    public string TipoCombustible { get; }
}""", None,
"La herencia es la relación más fuerte que existe entre dos clases: la derivada depende de los campos, del orden de construcción y de cada miembro público de la base, y solo puede tener <b>una</b> base (CS1721). Gastar esa única base en reutilizar una propiedad deja la jerarquía sin margen. Para reutilizar código sin la relación «es un», usa composición o un método estático, como hiciste con <code>Validar</code>."),
])

# =====================================================================  02 POLIMORFISMO
concept("02", "#7b3fa0", "Polimorfismo", "Cuando la llamada no va adonde crees",
"El polimorfismo tiene dos momentos: el <b>compilador</b> elige el método (sobrecarga) y el <b>runtime</b> elige la implementación (override). Casi todos los errores de esta sección salen de confundir los dos.",
[
rule("P1", "No mezcles un método virtual y una sobrecarga no virtual con el mismo nombre", "inc",
 "Vehiculo.cs:141 · virtual Acelerar() — Vehiculo.cs:147 · Acelerar(decimal) no virtual",
"""class MotoTurbo : Moto            // Moto no es sealed
{
    public void Acelerar(object modo) => ...;
}

var turbo = new MotoTurbo();
turbo.Acelerar(30m);   // ¿Vehiculo.Acelerar(decimal)?
((Vehiculo)turbo).Acelerar(30m);""",
"""// Nombres distintos para cosas distintas:
public virtual void Acelerar() { ... }           // efecto
public void AumentarVelocidad(decimal kmh)       // dato
    => VelocidadActual += kmh;

// Y Moto sellada (S1): nadie podrá añadirle
// sobrecargas que capturen tus llamadas.""",
"""turbo.Acelerar(30m)            → ⟨MotoTurbo.Acelerar(object) ← elegido⟩  · VelocidadActual = 0
((Vehiculo)turbo).Acelerar(30m) → Vehiculo.Acelerar(decimal)              · VelocidadActual = 30""",
"Regla de la especificación de C#: al buscar candidatos, <b>si algún método declarado en la clase más derivada es aplicable, los de las clases base se descartan</b> antes de comparar cuál encaja mejor. <code>decimal → object</code> es una conversión peor que <code>decimal → decimal</code>, pero ni se compara. Los <code>override</code> no cuentan como declarados en la derivada (pertenecen a la ranura de la base), por eso el problema solo aparece cuando alguien añade una sobrecarga nueva. El mismo código fuente cambia de significado según el <b>tipo de la variable</b>."),
rule("P2", "No sobrecargues por tipo derivado esperando que decida el objeto", "lab",
 "Test.cs:12 · Revisar(Vehiculo) — Test.cs:17 · Revisar(Moto) — demo de sobrecarga, paso 5",
"""public void Revisar(Vehiculo v) => ...  // "vehículo"
public void Revisar(Moto m)     => ...  // "moto"

Vehiculo v = moto;
test.Revisar(v);        // ❌ ¿"moto"?""",
"""// Que decida el objeto (runtime), no la variable:
public void Revisar(Vehiculo v) =>
    Console.WriteLine(v switch
    {
        Moto m => $"Revisando moto: {m.Marca}",
        _      => $"Revisando vehículo: {v.Marca}",
    });""",
"""Vehiculo v = moto;  test.Revisar(v)  →  ⟨Revisando vehículo: KTM Duke⟩""",
"La sobrecarga se resuelve al compilar y queda grabada en el IL como un token fijo (<code>callvirt Test::Revisar(Vehiculo)</code>). El objeto real no se consulta nunca. Si quieres que el comportamiento dependa del objeto, necesitas despacho dinámico: un miembro <code>virtual</code> en la jerarquía o un <code>switch</code> por tipo."),
rule("P3", "No uses new para «sobrescribir»", "ok",
 "Ningún miembro del proyecto oculta a otro con new ✓",
"""public new void Acelerar() { ... }   // ❌ oculta, no sobrescribe
Vehiculo v = coche;
v.Acelerar();       // ejecuta la versión de Vehiculo""",
"""public override void Acelerar() { ... }  // ✅ reemplaza""", None,
"En metadatos, <code>new</code> lleva el flag <code>NewSlot</code>: crea una <b>ranura nueva</b> en la vtable y deja la antigua apuntando a la base. <code>override</code> no lo lleva y <b>reutiliza</b> la ranura 6 (offset <code>0x30</code> en ARM64). La misma instrucción <code>ldr x1, [x1, #0x30]</code> encuentra, o no, tu versión según ese único bit."),
rule("P4", "No metas Console.WriteLine dentro del dominio", "inc",
 "25 llamadas a Console.WriteLine en 8 archivos de AutoShop.Store (Triciclo 6, Camion 4, Coche 4, Moto 4…)",
"""// Moto.cs
public override void Acelerar()
{
    Console.WriteLine("Acelerando motocicleta...");
}""",
"""// El dominio decide y devuelve; la App muestra.
public override string Acelerar() => "Acelerando motocicleta...";

// Program.cs
Console.WriteLine(moto.Acelerar());""", None,
"Un método <code>void</code> que escribe en consola no se puede comprobar en un test (no devuelve nada ni cambia estado) ni reutilizar en una API web o en una app de escritorio. Además, <code>Console</code> es un recurso global con un lock interno: llamarlo desde el dominio mezcla la lógica con la entrada/salida. En una biblioteca como <code>AutoShop.Store</code>, devuelve datos o lanza eventos y deja que quien la usa decida cómo mostrarlos."),
])

# =====================================================================  03 ENCAPSULAMIENTO
concept("03", "#1f7a5a", "Encapsulamiento", "Las puertas traseras",
"Encapsular no es poner <code>private</code>: es que <b>ningún camino</b> pueda dejar el objeto en un estado imposible. Una sola puerta sin validar invalida todas las demás. Aquí, las tres que encontré.",
[
rule("E1", "No dejes que un setter rompa la regla que protege otra propiedad", "res",
 "Vehiculo.cs:27-41 · el setter de VelocidadMaxima recorta VelocidadActual (líneas 36-39) ✓",
"""public decimal VelocidadMaxima { get; set; }

moto.VelocidadActual = 150m;   // recortada contra 300 ✓
moto.VelocidadMaxima = 100m;   // ❌ nadie re-comprueba""",
"""set
{
    ArgumentOutOfRangeException.ThrowIfNegative(value);
    field = value;
    if (VelocidadActual > value)
        VelocidadActual = value;   // ✅ re-aplica la regla
}""",
"""1.ª edición: VelocidadActual / VelocidadMaxima → 150 / 100
hoy:         VelocidadActual / VelocidadMaxima → 100 / 100
VelocidadMaxima = -1 → ArgumentOutOfRangeException""",
"La regla «la actual nunca supera la máxima» depende de dos propiedades, y ahora se comprueba en los dos caminos: el setter de <code>VelocidadActual</code> recorta contra la máxima y el de <code>VelocidadMaxima</code> baja la actual si hace falta. El recorte pasa por el setter de <code>VelocidadActual</code>, no por su campo: con <code>field</code> (C# 14) el campo de una propiedad solo se ve dentro de sus propios accesores, así que no hay forma de saltarse la validación por error.",
bad_lbl=ANTES, good_lbl=AHORA),
rule("E2", "No corrijas en silencio un valor inválido", "disc",
 "Vehiculo.cs:44-48 · set => field = Math.Clamp(value, 0, VelocidadMaxima): 500 pasa a 300 y −5 a 0",
"""moto.VelocidadActual = 500m;   // el que llama cree que va a 500
moto.VelocidadActual = -5m;    // y aquí que va a −5""",
"""// O falla rápido...
if (value < 0) throw new ArgumentOutOfRangeException(...);
// ...o el nombre dice lo que hace:
public void LimitarVelocidad(decimal kmh)
    => VelocidadActual = Math.Clamp(kmh, 0, VelocidadMaxima);""",
"""asigno 500 → ⟨300⟩
asigno −5  → ⟨0⟩""",
"Es discutible porque un coche real sí tiene un limitador. El problema es que <code>moto.VelocidadActual = 500m</code> <b>parece</b> una asignación normal y no lo es: el error del que llama desaparece sin dejar rastro. Si el recorte es intencional, ponlo en un método cuyo nombre lo diga. Si no lo es, lanza una excepción («fail fast»), como ya haces en <code>Camion.Cargar</code>."),
rule("E3", "No abras un segundo camino de escritura que se salte la validación", "inc",
 "RegistroInspeccion.cs:32 · set => _observaciones[index] = value — Agregar (línea 47) sí valida",
"""registro.Agregar("   ");     // ArgumentException ✓
registro.Agregar("Aceite");
registro[0] = "   ";          // ❌ indexador sin validar""",
"""public string this[int index]
{
    get => _observaciones[index];
    set => _observaciones[index] = Validada(value);
}

private static string Validada(string o) =>
    string.IsNullOrWhiteSpace(o)
        ? throw new ArgumentException(...)
        : o;   // Agregar también la usa""",
"""Agregar("   ")       → ArgumentException
registro[0] = "   "  → ⟨'   ' aceptado⟩""",
"Escribiste la regla una vez, dentro de <code>Agregar</code>. El indexador es otro método (<code>set_Item</code> en IL) que escribe en la misma lista sin pasar por ella. Además, el <code>set</code> lo <b>exige</b> el contrato <code>IRegistroInspeccion</code> (ver I2), así que cualquier implementación futura tendrá la misma puerta. La regla debe vivir en un único método por el que pasen todos los caminos de escritura."),
rule("E4", "No expongas la colección interna", "ok",
 "RegistroInspeccion.cs:7 · private readonly List<string> _observaciones ✓ — fuera solo sale una ReadOnlyCollection (líneas 20-22)",
"""public List<string> Observaciones { get; } = new();
registro.Observaciones.Clear();   // ❌ se salta todo""",
"""private readonly List<string> _observaciones = new();
private readonly ReadOnlyCollection<string> _vista;
    // = _observaciones.AsReadOnly(), en el constructor
public IReadOnlyList<string> Observaciones => _vista;""", None,
"<code>readonly</code> solo protege la <b>referencia</b> (el campo lleva el flag <code>InitOnly</code>), no el contenido: la lista sigue admitiendo <code>Add</code> y <code>Clear</code>. Tampoco basta con devolver la lista como <code>IReadOnlyList&lt;string&gt;</code>: el objeto sigue siendo la <code>List</code> y <code>(List&lt;string&gt;)registro.Observaciones</code> la recupera. El envoltorio <code>ReadOnlyCollection</code> no tiene ninguna lista detrás a la que hacer cast, y es lo que usa AutoShop."),
])

# =====================================================================  04 INTERFACES
concept("04", "#1d5fa8", "Interfaces", "Contratos que prometen de más o de menos",
"Una interfaz es una promesa pública: lo que pongas en ella lo tendrán que cumplir <b>todas</b> las implementaciones, presentes y futuras. Un error en el contrato se multiplica.",
[
rule("I1", "No pongas nombres genéricos a los miembros de una interfaz", "lab",
 "Interfaces/IImprimible.cs:5 y IExportable.cs:5 · void Ejecutar() en las dos — Document.cs usa implementación explícita",
"""interface IImprimible { void Ejecutar(); }
interface IExportable { void Ejecutar(); }

documento.Ejecutar();          // ❌ CS1061
((IImprimible)documento).Ejecutar();""",
"""interface IImprimible  { void Imprimir(); }
interface IExportable  { void Exportar(); }

documento.Imprimir();          // ✅ sin casts
documento.Exportar();""", None,
"Se hizo así a propósito para practicar la implementación explícita, y está bien como ejercicio. En código real, si dos interfaces chocan es porque el nombre no describe la capacidad. La implementación explícita se compila como un método <code>private</code> con un nombre largo (<code>AutoShop.Store.IImprimible.Ejecutar</code>), invisible desde la clase. Resérvala para cuando el choque sea inevitable (interfaces de terceros)."),
rule("I2", "No metas en el contrato operaciones que no todos deben tener", "inc",
 "Interfaces/IRegistroInspeccion.cs:7 · string this[int index] { get; set; }",
"""public interface IRegistroInspeccion
{
    string this[int index] { get; set; }  // ❌ obliga a modificar
    int TotalObservaciones { get; }
}""",
"""public interface IRegistroInspeccion
{
    string this[int index] { get; }      // ✅ consultar
    int TotalObservaciones { get; }
}
// Escribir es cosa de la clase concreta (Agregar)""", None,
"Quien recibe un <code>IRegistroInspeccion</code> (por ejemplo <code>Moto.Evaluar</code>) solo necesita <b>leer</b>. Con el <code>set</code> en el contrato, cualquier consumidor puede reescribir observaciones, y cualquier implementación nueva está obligada a ofrecer esa puerta (es el origen de E3). Principio de segregación de interfaces (ISP): el contrato pide lo mínimo que necesita quien lo usa."),
rule("I3", "No aceptes un parámetro que el método ignora", "inc",
 "Moto.cs:116 · Evaluar(IRegistroInspeccion registro) → Evaluar(true, \"Evaluación realizada\")",
"""public void Evaluar(IRegistroInspeccion registro)
{
    Evaluar(true, "Evaluación realizada");  // ❌ registro?
}""",
"""public void Evaluar(IRegistroInspeccion registro)
{
    bool hay = registro.TotalObservaciones > 0;
    Evaluar(hay, hay
        ? $"{registro.TotalObservaciones} observaciones revisadas"
        : "Sin observaciones: no se puede aprobar");
}""",
"""Evaluar(registro VACÍO) → EstaAprobado = ⟨True⟩ (Evaluación realizada)""",
"La firma es una promesa: «dame el registro y evaluaré según él». El compilador no avisa de parámetros sin usar en métodos públicos (sí lo hace el analizador IDE0060 si lo activas). El que llama no tiene forma de saber que su registro se tira a la basura: una moto sin una sola observación sale aprobada."),
rule("I4", "No dupliques interfaz y clase abstracta sin motivo", "ok",
 "IPieza.cs + Pieza.cs · la interfaz es el contrato público; la abstracta aporta código (Describir, ValidarMedida) ✓",
None,
"""public interface IPieza { decimal Area(); decimal Perimetro(); }

public abstract class Pieza : IPieza      // cumple el contrato
{                                          // y añade lo común
    public string Describir() => ...;
    protected static decimal ValidarMedida(...) => ...;
}""", None,
"Tener las dos solo se justifica si cada una aporta algo: la interfaz permite que algo ajeno a la jerarquía (una pieza importada, un mock) sea un <code>IPieza</code> sin heredar; la clase abstracta comparte código y validación. Si <code>Pieza</code> no tuviera nada concreto, sobraría.", good_lbl="Así está bien"),
])

# =====================================================================  05 SEALED
concept("05", "#a3242f", "sealed", "Lo que dejas abierto, alguien lo hereda",
"Una clase pública sin <code>sealed</code> es una invitación: cualquiera puede heredarla y meterle sobrecargas, como hizo el experimento P1. <b>Sellar después rompe a los clientes; abrir después no.</b>",
[
rule("S1", "No dejes abiertas por defecto las clases que no diseñaste para heredar", "inc",
 "Moto.cs:3, Camion.cs:3, Document.cs:3, RegistroInspeccion.cs:5, Test.cs:4 · public class sin sealed — Triciclo ya se selló (Triciclo.cs:13) ✓",
"""public class Moto : VehiculoMotorizado, IEvaluable
public class Camion : VehiculoMotorizado
public class RegistroInspeccion : IRegistroInspeccion
// ¿alguien diseñó su herencia? No: hay un único
// sealed override (Camion.Arrancar), el resto abierto""",
"""public sealed class Moto : VehiculoMotorizado, IEvaluable
public sealed class Camion : VehiculoMotorizado
public sealed class RegistroInspeccion : IRegistroInspeccion
// Coche, Triciclo, Cuadrado y Rectangulo ya lo son ✓""", None,
"Tres razones medidas en esta serie: (1) <b>seguridad del diseño</b>: el ataque de P1 (<code>class MotoTurbo : Moto</code>) solo es posible porque <code>Moto</code> está abierta; (2) <b>rendimiento</b>: con <code>sealed</code> el JIT desvirtualiza e inserta las llamadas sin depender del perfil (doc. 05 de bajo nivel); (3) <b>evolución</b>: quitar <code>sealed</code> más adelante no rompe a nadie, pero añadirlo sí. El analizador CA1852 que lo sugiere <b>solo se activa para tipos internal</b>, así que en tus clases públicas nadie te avisará.",
note="Desde la 1.ª edición se selló <code>Triciclo</code>. Sellar <code>Camion</code> cerraría también el hueco que dejó H1: hoy una derivada suya todavía puede asignar <code>NumeroRuedas</code>."),
rule("S2", "No confundas sealed con inmutable", "ok",
 "Coche.cs:3 · sealed — Coche.cs:5 · public string Traccion { get; set; } (sigue siendo mutable)",
"""public sealed class Coche ... { public string Traccion { get; set; } }
// "Es sealed, ya nadie lo puede cambiar"  ❌""",
"""// sealed  → controla la HERENCIA
// { get; } / init / readonly → controlan el ESTADO
public decimal Lado { get; }        // Cuadrado.cs:7 ✓""", None,
"<code>sealed</code> es un flag del <b>tipo</b> en los metadatos (<code>TypeAttributes.Sealed</code>); no toca ningún campo ni propiedad. La inmutabilidad se decide miembro a miembro: <code>Cuadrado</code> es sellado <i>e</i> inmutable; <code>Coche</code> es sellado y mutable.", good_lbl="Cada cosa con su herramienta"),
], brk=False)

# =====================================================================  06 SOBRECARGA
concept("06", "#b3830f", "Sobrecarga", "El mismo nombre, otra promesa",
"Las sobrecargas deben ser <b>la misma operación</b> con distintas entradas. Si hacen cosas distintas, el nombre miente; si aceptan entradas imposibles, el compilador no podrá protegerte.",
[
rule("So1", "No hagas que una sobrecarga haga algo distinto de lo que dice el nombre", "inc",
 "RegistroInspeccion.cs:57 · Agregar(params string[]) une todo en UNA observación",
"""public void Agregar(params string[] observaciones)
{
    Agregar(string.Join(", ", observaciones)); // ❌
}

registro.Agregar("B", "C", "D");""",
"""public void Agregar(string primera,
                    params string[] resto)
{
    Agregar(primera);
    foreach (string observacion in resto)
    {
        Agregar(observacion);        // ✅ una a una
    }
}""",
"""Agregar("B", "C", "D") añade ⟨1 observación: 'B, C, D'⟩""",
"Quien lee <code>Agregar(\"B\", \"C\", \"D\")</code> espera tres observaciones. <code>TotalObservaciones</code>, el indexador y <code>BuscarIndice</code> trabajan sobre la lista, y para ellos <code>\"B, C, D\"</code> es un único elemento. Lo mismo pasa con <code>Calculadora.Suma(string, string)</code>, que concatena: «sumar» textos no es la misma operación que sumar números (ver St2)."),
rule("So2", "No dejes que params acepte cero argumentos si cero es inválido", "inc",
 "RegistroInspeccion.cs:57 · Agregar(params string[]) admite registro.Agregar()",
"""registro.Agregar();   // compila... y falla""",
"""// Al menos uno, exigido en la firma:
public void Agregar(string primera,
                    params string[] resto)

registro.Agregar();     // ❌ CS1501 al compilar""",
"""registro.Agregar() → ⟨ArgumentException: La observación no puede estar vacía. (Parameter 'observacion')⟩""",
"Con cero argumentos el compilador pasa <code>Array.Empty&lt;string&gt;()</code> (sin reservar memoria, doc. 06 de bajo nivel). <code>string.Join</code> de un array vacío da <code>\"\"</code>, y la validación de la otra sobrecarga lanza un mensaje que habla de un parámetro <code>observacion</code> que el que llama ni siquiera escribió. La firma <code>(string primera, params string[] resto)</code> traslada la regla «al menos uno» al compilador: con ella, <code>Agregar()</code> da CS1501 («ninguna sobrecarga acepta 0 argumentos») y <code>Agregar(\"A\")</code> sigue eligiendo <code>Agregar(string)</code>, porque la forma normal gana a la expandida."),
rule("So3", "No uses parámetros opcionales en una API pública que va a cambiar", "ok",
 "Moto.cs:111 · Evaluar(bool) es una sobrecarga, no un parámetro opcional ✓",
"""// Biblioteca v1
public void Evaluar(bool aprobado,
    string observaciones = "Evaluación realizada");
// v2 cambia el texto: los programas ya
// compilados siguen con el de v1  ❌""",
"""public void Evaluar(bool aprobado) =>
    Evaluar(aprobado, "Evaluación realizada");
// El texto vive en la biblioteca:
// cambiarlo llega a todos  ✅""", None,
"El valor por defecto de un parámetro opcional se <b>copia en el IL de quien llama</b> al compilar (<code>ldstr \"Evaluación realizada\"</code> dentro de <code>Program</code>), igual que una <code>const</code> (St4). Una sobrecarga mantiene el valor en el ensamblado de la biblioteca. Entre ensamblados que se versionan por separado, como <code>AutoShop.App</code> y <code>AutoShop.Store</code>, la sobrecarga es la opción segura."),
rule("So4", "No añadas sobrecargas que vuelvan ambiguo el null", "lab",
 "Test.cs:17 · Revisar(Moto) — Test.cs:22 · Revisar(string?) — demo de CS0121",
"""public void Revisar(Moto moto) ...
public void Revisar(string? texto) ...

test.Revisar(null);   // ❌ CS0121: ¿Moto o string?""",
"""// Entradas sin solapamiento; el "sin dato",
// explícito:
public void RevisarSinVehiculo() ...""", None,
"<code>null</code> se convierte a cualquier tipo de referencia. Con <code>Revisar(Vehiculo)</code> y <code>Revisar(Moto)</code> no había problema (Moto es más específica). Con <code>Revisar(string?)</code> aparecen dos candidatos <b>sin relación entre sí</b> y ninguno es mejor: añadir una sobrecarga puede romper llamadas que antes compilaban. Se dejó a propósito para el laboratorio."),
])

# =====================================================================  07 ABSTRACTAS
concept("07", "#0f6f8f", "Clases abstractas", "La base que se ejecuta primero",
"El constructor de una clase abstracta se ejecuta <b>antes</b> que cualquier validación de sus derivadas. Lo que haga ahí ya está hecho aunque la construcción falle después.",
[
rule("A1", "No pongas efectos secundarios en el constructor de la base", "inc",
 "Vehiculo.cs:88 · _totalCreados++ — VehiculoMotorizado.cs:33 valida la potencia DESPUÉS",
"""// Vehiculo
protected Vehiculo() { _totalCreados++; }    // ① cuenta

// VehiculoMotorizado
: base(...)                                  // ① ya ocurrió
{
    PotenciaMotor = Validar.MayorQueCero(...);  // ② lanza
}""",
"""// Contar es cosa de quien registra, no del constructor:
public sealed class Flota
{
    private readonly List<Vehiculo> _vehiculos = new();
    public int Total => _vehiculos.Count;
    public void Registrar(Vehiculo v) => _vehiculos.Add(v);
}""",
"""TotalCreados antes: 8
new Moto(..., potencia: 0m, ...)  → ArgumentOutOfRangeException
TotalCreados después: ⟨9⟩   ← contó una moto que no existe""",
"Orden real en IL: inicializadores de la derivada → <code>call VehiculoMotorizado::.ctor</code> → <code>call Vehiculo::.ctor</code> (aquí se ejecuta el <code>++</code>) → vuelta al cuerpo de <code>VehiculoMotorizado</code> (aquí salta la excepción). El objeto a medias lo recoge el GC, pero el contador estático ya cambió. Cualquier efecto externo en el constructor de una base (registrar, escribir en disco, suscribirse a un evento) tiene el mismo problema."),
rule("A2", "No hagas públicos los constructores de una clase abstracta", "ok",
 "Vehiculo.cs:86, 91 · VehiculoMotorizado.cs:23 · todos protected ✓",
"""public abstract class Vehiculo
{
    public Vehiculo(...) { }   // ❌ public, pero nadie puede usarlo
}""",
"""public abstract class Vehiculo
{
    protected Vehiculo(...) { }  // ✅ dice la verdad
}""", None,
"<code>new Vehiculo(...)</code> da CS0144 aunque el constructor sea público: el tipo lleva el flag <code>Abstract</code> y el runtime se niega a crearlo. Un constructor <code>public</code> solo engaña al lector y a la documentación. El analizador CA1012 lo detecta."),
rule("A3", "No uses abstract cuando hay un comportamiento por defecto razonable (ni al revés)", "ok",
 "Vehiculo.cs:141 · Acelerar virtual — VehiculoMotorizado.cs:38 · Arrancar abstract — Vehiculo.cs:108 · MostrarInformacion no virtual ✓",
None,
"""public virtual void Acelerar() { ... }      // hay un "por defecto"
public abstract void Arrancar();            // cada motor arranca distinto
public string MostrarInformacion() => ...;  // el formato NO se toca
protected abstract string DetalleEspecifico();""", None,
"Tres niveles de libertad, y tu código usa cada uno donde toca: <b>abstract</b> obliga (ranura sin código, RVA = 0), <b>virtual</b> permite y <b>no virtual</b> prohíbe. Que <code>MostrarInformacion</code> no sea virtual es lo que convierte al método plantilla en una garantía: ninguna derivada puede cambiar el formato, solo aportar el detalle. Desde la 1.ª edición, además, <code>ToString()</code> es <code>sealed override</code> (Vehiculo.cs:117): tampoco se puede cambiar el formato por esa vía.", good_lbl="Así está bien"),
], brk=False)

# =====================================================================  08 STATIC
concept("08", "#4f6d2b", "static", "Estado compartido por todos, y por todos los hilos",
"Un miembro estático es una sola copia para todo el proceso. Si es <b>de solo lectura</b>, es inofensivo. Si <b>cambia</b>, es una variable global, con todos sus problemas.",
[
rule("St1", "No uses estado estático mutable (y menos sin sincronizar)", "inc",
 "Vehiculo.cs:9 · private static int _totalCreados — Vehiculo.cs:88 · _totalCreados++",
"""private static int _totalCreados;
protected Vehiculo() { _totalCreados++; }

Parallel.For(0, 200_000, _ =>
    new Moto("X", "Y", 100m, 2, 10m, "Gasolina", 100));""",
"""// Mínimo: incremento atómico
Interlocked.Increment(ref _totalCreados);

// Mejor: sin estado global (ver A1)
var flota = new Flota();
flota.Registrar(moto);   // cada flota cuenta lo suyo""",
"""esperado +200000, contado ⟨+93636⟩     (otra ejecución: ⟨+71654⟩)
con Interlocked.Increment:  200000 / 200000""",
"Capturado con <code>DOTNET_JitDisasm</code> en ARM64 sobre un contador estático idéntico: <code>_totalCreados++</code> son <b>tres</b> instrucciones: <code>ldr w1,[x0]</code> (leer), <code>add w1,w1,#1</code> (sumar) y <code>str w1,[x0]</code> (escribir). Si dos núcleos leen el mismo valor, los dos escriben el mismo resultado y se pierde una cuenta. <code>Interlocked.Increment</code> se compila a <b>una</b> instrucción atómica, <code>ldaddal w1, w0, [x0]</code> (extensión LSE de ARMv8.1). Además, el estado estático sobrevive entre tests: xUnit ejecuta clases de test en paralelo y los resultados dependerían del orden."),
rule("St2", "No conviertas una clase estática en un cajón de sastre", "inc",
 "Calculadora.cs:13-19 · Suma(int,int), Suma(string,string) y KmhAMph en la misma clase",
"""public static class Calculadora
{
    public static int Suma(int a, int b) ...         // aritmética
    public static string Suma(string a, string b) ...// ¿concatenar?
    public static decimal KmhAMph(decimal kmh) ...   // unidades
}""",
"""public static class ConversorUnidades
{
    public const decimal KmPorMilla = 1.609344m;
    public static decimal KmhAMph(decimal kmh) => ...;
}
// Suma solo existía como ejemplo de sobrecarga""", None,
"Es la clase «Util» del artículo de <code>static</code> con otro nombre: tres responsabilidades sin relación y un nombre que no describe ninguna. Una clase estática no se puede inyectar ni sustituir en un test, así que conviene que sea <b>pequeña y pura</b> (sin estado, sin E/S), como <code>Validar</code>, que sí cumple."),
rule("St3", "No escondas dependencias estáticas como DateTime.Now", "res",
 "Moto.cs:35 · public TimeProvider Reloj { get; init; } = TimeProvider.System — usado en Moto.cs:27, 98, 107 ✓",
"""public int? DiasDesdeEvaluacion =>
    (DateTime.Now - FechaEvaluacion)?.Days;
// ¿Cómo pruebas "más de 30 días" sin esperar 30 días?""",
"""public TimeProvider Reloj { get; init; }
    = TimeProvider.System;

public int? DiasDesdeEvaluacion =>
    (Reloj.GetLocalNow().DateTime - FechaEvaluacion)?.Days;

// Test: new Moto(...) { Reloj = relojFalso }""",
"""reloj fijo, sin evaluar          → DiasDesdeEvaluacion = null
Evaluar(true) y el reloj avanza 40 días → DiasDesdeEvaluacion = 40""",
"<code>DateTime.Now</code> es una llamada estática al reloj del sistema: el resultado cambia en cada ejecución y no se puede controlar desde fuera. <code>TimeProvider</code> (incluido en .NET desde la versión 8) es una clase abstracta: los tests le pasan a la moto un reloj falso y deciden qué hora es. Se inyecta con <code>init</code> en lugar de por constructor: el valor por defecto es el reloj real y ninguna llamada existente a <code>new Moto(...)</code> cambia. Para fechas que se guardan o comparan entre máquinas, mejor <code>UtcNow</code>.",
bad_lbl=ANTES, good_lbl=AHORA),
rule("St4", "No uses public const para valores que puedan cambiar", "ok",
 "Calculadora.cs:17 · public const decimal KmPorMilla = 1.609344m — es una constante física ✓",
"""public const decimal IvaGeneral = 0.21m;   // ❌ cambia por ley""",
"""public static readonly decimal IvaGeneral = 0.21m;  // ✅
public const decimal KmPorMilla = 1.609344m;       // ✅ nunca cambia""",
"""IL de un método que devuelve Calculadora.KmPorMilla:
ldc.i4 1609344 · ldc.i4.0 · ldc.i4.0 · ldc.i4.0 · ldc.i4.6
⟨newobj Decimal::.ctor(Int32, Int32, Int32, Boolean, Byte)⟩   ← 1609344 × 10⁻⁶, copiado""",
"Una <code>const</code> se copia en el IL de <b>quien la usa</b>; el campo de <code>Calculadora</code> ni se lee. Si la biblioteca cambia el valor y el programa no se recompila, sigue usando el viejo. Con <code>decimal</code> hay un detalle extra: el CLR no tiene literales decimal, así que el campo es en realidad <code>static initonly</code> con un atributo <code>[DecimalConstant]</code>, y el consumidor reconstruye el número con <code>newobj</code>. <code>static readonly</code> se lee siempre del ensamblado que lo define."),
])

# =====================================================================  09 EXTENSIONES
concept("09", "#b5495b", "Métodos de extensión", "Comodidad que no se ve en la clase",
"Una extensión parece un método del tipo, pero es un método estático de <b>otra</b> clase. Úsala para lo que no puedes o no debes meter en el tipo, no para esconder reglas de negocio.",
[
rule("X1", "No uses extensiones para reglas de negocio de tus propios tipos", "disc",
 "VehiculoExtensions.cs:13 · EsDeportivo(this Vehiculo) => VelocidadMaxima >= 250m",
"""public static bool EsDeportivo(this Vehiculo v)
    => v.VelocidadMaxima >= 250m;   // ❌ regla + número mágico
// Quien lea Vehiculo.cs no sabrá que existe""",
"""// La regla, en el tipo, con nombre:
public const decimal UmbralDeportivo = 250m;
public bool EsDeportivo => VelocidadMaxima >= UmbralDeportivo;

// Extensiones para lo que NO es del dominio:
public static ResumenVehiculo ToResumen(this Vehiculo v) ...""", None,
"Es discutible: se hizo así para practicar extensiones sobre tipos propios, y separar presentación o conversiones (<code>VelocidadMaximaMph</code>, <code>ToResumen</code>) del modelo es un uso legítimo. Pero «qué es un deportivo» es una regla del dominio: si vive fuera del tipo, no aparece en su documentación ni la pueden usar sus derivadas, y el <code>250m</code> queda como número mágico."),
rule("X2", "No nombres una extensión igual que un método de instancia", "ok",
 "Ninguna extensión del proyecto coincide con un miembro de instancia ✓",
"""public static void Acelerar(this Vehiculo v) => ...;
moto.Acelerar();   // ❌ ignorada en silencio: gana Moto.Acelerar()""", None, None,
"El compilador busca primero en los miembros del tipo y solo si no encuentra ninguno aplicable mira las extensiones de los <code>using</code>. No da ni un aviso. Si mañana <code>Vehiculo</code> añade un <code>EsDeportivo()</code>, tu extensión deja de llamarse sin que cambie una sola línea del código que la usa."),
rule("X3", "No metas extensiones en un namespace que todo el mundo importa", "ok",
 "StringExtensions.cs:1 · namespace AutoShop.Store.Extensions ✓ — hay que pedirlas con un using",
"""namespace System;                       // ❌
public static class StringExtensions { ... }""",
"""namespace AutoShop.Store.Extensions;    // ✅ opt-in
// Program.cs: using AutoShop.Store.Extensions;""", None,
"Una extensión sobre <code>string</code> en <code>System</code> aparecería en el IntelliSense de <b>cualquier</b> texto de cualquier proyecto que use la biblioteca. Con un namespace propio, solo la ve quien la pide. Por eso quitar el <code>using</code> da CS1061: es la prueba de que la extensión no forma parte del tipo."),
], brk=False)

# =====================================================================  10 ANÓNIMOS
concept("10", "#6b5b3e", "Tipos anónimos y record", "Datos sin nombre que no deben salir de casa",
"Un tipo anónimo es una clase <code>internal sealed</code> generada por el compilador. Vale dentro del método donde nace; fuera de él, necesitas un nombre.",
[
rule("An1", "No uses dynamic para sacar un tipo anónimo de su ensamblado", "lab",
 "Reportes.cs:11 · public static string MarcaDesdeDinamico(dynamic dato) — antiejemplo del paso 4",
"""// AutoShop.Store
public static string MarcaDesdeDinamico(dynamic dato)
    => (string)dato.Marca;

// AutoShop.App
Reportes.MarcaDesdeDinamico(new { Marca = "BMW" });""",
"""public sealed record ResumenVehiculo(
    string Tipo, string Marca, decimal Mph);

Reportes.Linea(coche.ToResumen());   // ✅ comprobado al compilar""",
"""⟨RuntimeBinderException: 'object' does not contain a definition for 'Marca'⟩""",
"El tipo anónimo es <code>internal</code>: desde <code>AutoShop.Store</code> el binder de <code>dynamic</code> no puede verlo y lo trata como <code>object</code>. Falla aunque la propiedad exista. Además, cada llamada <code>dynamic</code> pasa por el binder de <code>Microsoft.CSharp</code>, que resuelve el miembro al ejecutar y lo guarda en una caché. Aquí se dejó como antiejemplo; en una biblioteca real lo eliminaría y la demo iría en el proyecto de laboratorio."),
rule("An2", "No compares tipos anónimos con ==", "ok",
 "Program.cs:287 · claveA == claveB solo aparece como demostración del paso 2 ✓",
"""var a = new { TipoCombustible = "Gasolina", Deportivo = true };
var b = new { TipoCombustible = "Gasolina", Deportivo = true };
if (a == b) { ... }      // ❌ False""",
"""if (a.Equals(b)) { ... }   // ✅ True: compara valores
// o usa un record, que redefine también ==""", """a.Equals(b) → True
a == b      → ⟨False⟩""",
"El compilador genera <code>Equals</code> y <code>GetHashCode</code> por valor (por eso <code>GroupBy</code> funciona con claves anónimas), pero <b>no</b> redefine <code>==</code>, que sigue comparando referencias. Un <code>record</code> sí genera <code>operator ==</code>."),
rule("An3", "No uses ToString() de un record como identidad", "ok",
 "ResumenVehiculo.cs:11 · record con decimal Mph — hoy solo se imprime ✓",
"""var clave = resumen.ToString();       // ❌ como clave de diccionario
cache[clave] = ...;""",
"""cache[resumen] = ...;   // ✅ el record ya tiene Equals/GetHashCode""",
"""new ResumenVehiculo("Coche","BMW",155.3m) == new(... 155.30m) → True
ToString() → ResumenVehiculo { ..., Mph = ⟨155.30⟩ }   ← iguales, pero se imprimen distinto""",
"Un <code>decimal</code> guarda el número <b>y su escala</b>: 155.3 es 1553×10⁻¹ y 155.30 es 15530×10⁻². <code>Equals</code> compara el valor numérico (iguales), pero <code>ToString()</code> respeta la escala. Dos records iguales pueden producir textos distintos, así que el texto no sirve como identidad."),
])

# =====================================================================  11 NULLABLES
concept("11", "#3f51b5", "Tipos nullables", "null con tipo y null con permiso",
"<code>int?</code> es un tipo real que el runtime comprueba. <code>string?</code> es solo una anotación que el compilador comprueba. Confundirlos lleva a creer que estás protegido cuando no lo estás.",
[
rule("N1", "No silencies avisos con ! ni confíes en que la anotación existe al ejecutar", "lab",
 "Program.cs:417 · indiceFrenos!.Value — usado a propósito para mostrar la excepción",
"""int? indice = registro.BuscarIndice("frenos");
Console.WriteLine(indice!.Value);   // ❌ silencia CS8629

private readonly string _dato;      // "nunca null"...""",
"""if (indice is int i) { ... }        // ✅ el compilador ayuda
int pos = indice ?? -1;""",
"""indiceFrenos!.Value → ⟨InvalidOperationException⟩
campo string no nullable leído desde el constructor de la base (H3) → ⟨_dato=null⟩""",
"El <code>!</code> no genera ninguna instrucción: solo apaga el aviso. Y las anotaciones de referencia (<code>string</code> frente a <code>string?</code>) son un atributo <code>[Nullable]</code> que el runtime ignora: H3 demostró un campo <code>string</code> que vale <code>null</code> sin ningún aviso. Con <code>TreatWarningsAsErrors</code> tienes una red muy buena, pero solo cubre lo que el compilador puede ver."),
rule("N2", "No uses valores mágicos para decir «no hay»", "ok",
 "Moto.cs:16 · DateTime? FechaEvaluacion — RegistroInspeccion.cs:65 · int? BuscarIndice ✓",
"""public DateTime FechaEvaluacion { get; }  // 01/01/0001 = "no"
public int BuscarIndice(string t)          // -1 = "no está"  ❌""",
"""public DateTime? FechaEvaluacion { get; }  // null = sin evaluar
public int? BuscarIndice(string texto)     // null = no está  ✅""", None,
"Un <code>-1</code> es un <code>int</code> válido: el compilador no puede obligarte a comprobarlo y <code>registro[-1]</code> compila. Con <code>int?</code>, usarlo como <code>int</code> da CS0266 hasta que tratas el <code>null</code>. Coste medido: <code>int?</code> ocupa 8 B frente a 4 B, <code>DateTime?</code> 16 B frente a 8 B."),
rule("N3", "No compares un nullable con <, > esperando que cubra el null", "ok",
 "Moto.cs:27 · int? DiasDesdeEvaluacion — Program.cs:437 lo trata con 'dias is null || dias > 30' ✓",
"""if (moto.DiasDesdeEvaluacion > 30)   // ❌ nunca evaluada → False
    Revisar(moto);""",
"""if (moto.DiasDesdeEvaluacion is null or > 30)   // ✅
    Revisar(moto);""",
"""dias = null  →  dias > 30: ⟨False⟩   dias <= 30: ⟨False⟩   ¿necesita revisión? True (con is null)""",
"Los operadores elevados (<i>lifted</i>) devuelven <code>false</code> en <b>todas</b> las comparaciones de orden si un lado es <code>null</code>. Por eso <code>dias &gt; 30</code> y <code>dias &lt;= 30</code> son falsas a la vez: la moto que nunca se evaluó, justo la que más necesita revisión, se queda fuera. El patrón <code>is null or &gt; 30</code> lo dice explícitamente."),
])

# =====================================================================  12 TRANSVERSAL
concept("12", "#14213d", "Transversal", "Lo que no es de un solo concepto",
"Dos detalles que afectan a todo el proyecto y que hacen que los fallos anteriores pasen desapercibidos.",
[
rule("T1", "No dejes clases de prueba en la biblioteca de producción", "lab",
 "Test.cs:4 · public class Test en AutoShop.Store",
"""namespace AutoShop.Store;
public class Test { public void Revisar(...) ... }""",
"""// Si es una demo: en AutoShop.App o en el lab.
// Si es dominio: con su nombre real.
public sealed class Revisor { ... }""", None,
"<code>Test</code> se publica en la DLL como parte de tu API (cualquiera puede hacer <code>new Test()</code>), no describe ninguna responsabilidad y choca con el vocabulario del proyecto de tests. Se creó para los ejemplos de sobrecarga: su sitio es el proyecto de la aplicación o un laboratorio."),
rule("T2", "No dejes los errores sin un test que los atrape", "inc",
 "tests/AutoShop.Tests · 196 tests, ninguno sobre los fallos de este documento (1.ª edición: un único Test1() vacío)",
"""// IndexadoresTests.cs: el indexador solo se LEE
Assert.Equal("C", registro[^1]);
Assert.Equal(["B", "C"], registro[1..]);
// Nadie prueba registro[0] = "   " (E3),
// ni Evaluar con un registro vacío (I3)""",
"""[Fact]
public void Camion_NoPermiteCambiarRuedas() ...      // H1
[Fact]
public void Indexador_ValidaComoAgregar() ...        // E3
[Fact]
public void Evaluar_RegistroVacio_NoAprueba() ...    // I3
[Fact]
public void Construccion_Fallida_NoCuenta() ...      // A1""", None,
"Desde la 1.ª edición el proyecto tiene una suite de verdad (xUnit y Moq, 196 tests), pero cubre lo que se añadió en las lecciones 12 a 36. Los cuatro fallos que siguen abiertos entre los más graves (St1, E3, I3, A1) pasan la suite entera sin que falle nada. Cada experimento de este documento es, literalmente, un test que fallaría hoy: primero el test en rojo, luego el arreglo, luego verde. Y si alguien rompe la regla otra vez, el test lo dirá."),
], brk=False)

# ===================================================================== montaje
ALL = [r for c in C for r in c["rules"]]
tot = {k: sum(1 for r in ALL if r["status"] == k) for k in BADGE}

def tally(rules):
    t = {k: sum(1 for r in rules if r["status"] == k) for k in BADGE}
    parts = []
    if t["inc"]: parts.append(f'<b style="color:var(--bad)">{t["inc"]} incumple</b>')
    if t["res"]: parts.append(f'<b style="color:var(--res)">{t["res"]} resuelto</b>')
    if t["disc"]: parts.append(f'<b style="color:var(--disc)">{t["disc"]} discutible</b>')
    if t["lab"]: parts.append(f'<b style="color:var(--lab)">{t["lab"]} a propósito</b>')
    if t["ok"]: parts.append(f'<b style="color:var(--good)">{t["ok"]} cumple</b>')
    return f'{len(rules)} reglas<br>' + "<br>".join(parts)

cover = f"""<section class="cover"><div class="grid"></div>
<div class="kick">AutoShop · Antipatrones de POO en C# · .NET 11</div>
<h1>Lo que <em>no</em><br>haría</h1>
<div class="sub">{len(ALL)} reglas para los 11 conceptos de las lecciones 1 a 11. Cada una contrastada con <b>tu código real</b>: dónde la cumples, dónde la incumples y qué pasa por debajo cuando la incumples.<br><b>2.ª edición</b>: todo se volvió a comprobar sobre el código tras la lección 36; {tot["res"]} fallos de la 1.ª edición ya están resueltos.</div>
<div><span class="stamp">Comprobado ejecutando · no es teoría</span></div>
<div class="big">
<div class="r"><b>{tot["inc"]}</b><span>INCUMPLE · arreglar</span></div>
<div class="s"><b>{tot["res"]}</b><span>RESUELTO · desde la 1.ª ed.</span></div>
<div class="y"><b>{tot["disc"]}</b><span>DISCUTIBLE · decidir</span></div>
<div class="l"><b>{tot["lab"]}</b><span>A PROPÓSITO · laboratorio</span></div>
<div class="g"><b>{tot["ok"]}</b><span>CUMPLE · mantener</span></div>
</div>
<div class="how">
<div><h4>Cómo leer cada tarjeta</h4><ul>
<li><b>Código</b> que no escribiría, a la izquierda, y la alternativa, a la derecha.</li>
<li><b>Ubicación</b>: archivo y línea de AutoShop donde se cumple o se incumple.</li>
<li><b>Comprobado</b>: salida literal de un experimento ejecutado sobre tu <code>AutoShop.Store</code>.</li>
<li><b>Por debajo</b>: la razón en el IL, la memoria o el JIT.</li></ul></div>
<div><h4>Las cinco etiquetas</h4><ul>
<li><span class="badge inc">Incumple</span> un fallo real del proyecto.</li>
<li><span class="badge res">Resuelto</span> fallaba en la 1.ª edición; ya no.</li>
<li><span class="badge disc">Discutible</span> depende del diseño; hay que decidir.</li>
<li><span class="badge lab">A propósito · laboratorio</span> se dejó así para practicar.</li>
<li><span class="badge ok">Cumple</span> ya está bien; la regla explica por qué.</li></ul></div>
</div>
<div class="foot"><span>2.ª edición · commit b247ec7 · SDK 11.0.100 · macOS ARM64</span><span>Complementa a guia-poo-autoshop.pdf y docs/bajo-nivel/</span></div>
</section>"""

TOP = [
 ("St1", "El contador estático pierde más de la mitad de las cuentas", "200 000 motos creadas en paralelo y solo se contaron 93 636. <code>++</code> son tres instrucciones (leer, sumar, escribir) y dos núcleos se pisan.", "Vehiculo.cs:88"),
 ("E3", "El indexador acepta lo que Agregar rechaza", "<code>registro[0] = \"   \"</code> guarda una observación en blanco; el contrato de la interfaz obliga a tener esa puerta.", "RegistroInspeccion.cs:32"),
 ("I3", "Una moto se aprueba con un registro vacío", "<code>Evaluar(IRegistroInspeccion)</code> ignora el registro y aprueba siempre.", "Moto.cs:116"),
 ("A1", "Se cuentan vehículos que nunca llegaron a existir", "El <code>++</code> del constructor de la base se ejecuta antes de que la derivada valide la potencia.", "Vehiculo.cs:88"),
 ("H2", "Un coche recién creado no puede pasar de 0 km/h", "<code>new Coche { Marca = …, Modelo = … }</code> deja <code>VelocidadMaxima</code> en 0, y cualquier velocidad se recorta a 0 sin avisar.", "Coche.cs:13"),
]
top = "".join(f'<li><div><b class="t">{t}</b>{d}</div><div class="w">{rid}<br>{w}</div></li>' for rid, t, d, w in TOP)

VAR = {"inc": "bad", "res": "res", "disc": "disc", "lab": "lab", "ok": "good"}
rows = ""
for c in C:
    t = {k: sum(1 for r in c["rules"] if r["status"] == k) for k in BADGE}
    n = len(c["rules"])
    bar = "".join(f'<i style="width:{t[k]/n*100:.1f}%;background:var(--{VAR[k]})"></i>' for k in ["inc","res","disc","lab","ok"] if t[k])
    rows += f'<tr style="--c:{c["color"]}"><td><span class="dot"></span>{c["num"]} · {c["kicker"]}</td><td class="n">{n}</td><td class="n" style="color:var(--bad)">{t["inc"] or "·"}</td><td class="n" style="color:var(--res)">{t["res"] or "·"}</td><td class="n" style="color:var(--disc)">{t["disc"] or "·"}</td><td class="n" style="color:var(--lab)">{t["lab"] or "·"}</td><td class="n" style="color:var(--good)">{t["ok"] or "·"}</td><td><div class="bar">{bar}</div></td></tr>'

summary = f"""<h2 class="sec">Los cinco hallazgos más graves</h2>
<p class="secsub">Fallos reales que hoy compilan sin avisos ni errores, ordenados por impacto. Todos reproducidos de nuevo ejecutando código contra el <code>AutoShop.Store</code> actual. El de las 3 ruedas (H1), que estaba en la 1.ª edición, ya no compila desde fuera.</p>
<ol class="top">{top}</ol>
<h2 class="sec">Marcador por concepto</h2>
<p class="secsub">Cuántas reglas cumple el proyecto en cada concepto. Las marcadas «a propósito» son ejercicios que se dejaron así para los laboratorios.</p>
<table><tr><th>Concepto</th><th>Reglas</th><th>Incumple</th><th>Resuelto</th><th>Discutible</th><th>A propósito</th><th>Cumple</th><th>Proporción</th></tr>{rows}
<tr><td><b>Total</b></td><td class="n"><b>{len(ALL)}</b></td><td class="n" style="color:var(--bad)"><b>{tot["inc"]}</b></td><td class="n" style="color:var(--res)"><b>{tot["res"]}</b></td><td class="n" style="color:var(--disc)"><b>{tot["disc"]}</b></td><td class="n" style="color:var(--lab)"><b>{tot["lab"]}</b></td><td class="n" style="color:var(--good)"><b>{tot["ok"]}</b></td><td></td></tr></table>
<div class="pagebreak"></div>"""

body = ""
for i, c in enumerate(C):
    first, rest = c["rules"][0]["html"], "".join(r["html"] for r in c["rules"][1:])
    body += f"""<section class="c" style="--c:{c['color']}"><div class="head"><div class="concept"><div class="num">{c['num']}</div><div><div class="k">{c['kicker']}</div><h2>{c['title']}</h2></div><div class="tally">{tally(c['rules'])}</div></div>
<p class="intro">{c['intro']}</p>{first}</div>{rest}</section>"""

PLAN = [
 ("a", "T2", "Escribir como tests xUnit los experimentos de St1, A1, E3, I3, H2 y So1, antes de arreglar", "tests/AutoShop.Tests"),
 ("a", "St1 · A1", "Quitar el contador estático del constructor; contar en una clase Flota (o, como mínimo, Interlocked.Increment)", "Vehiculo.cs:9, 88"),
 ("a", "E3 · I2", "Una única validación para Agregar y el indexador; quitar el set del contrato", "RegistroInspeccion.cs:32 · IRegistroInspeccion.cs:7"),
 ("a", "I3", "Evaluar(IRegistroInspeccion) debe usar el registro", "Moto.cs:116"),
 ("a", "H2", "Eliminar Coche() (o usar required); que VelocidadMaxima rechace también el 0", "Coche.cs:13 · Vehiculo.cs:33 · Program.cs:78"),
 ("m", "So1 · So2", "Agregar(string primera, params string[] resto) con foreach", "RegistroInspeccion.cs:57"),
 ("m", "S1 · H1", "Sellar Moto, Camion, RegistroInspeccion y Document (Test se mueve: T1); NumeroRuedas solo con get y sin Triciclo.AsignarRuedas()", "4 archivos · Vehiculo.cs:74 · Triciclo.cs:29"),
 ("m", "P1", "Renombrar Acelerar(decimal) a AumentarVelocidad(decimal)", "Vehiculo.cs:147"),
 ("b", "P4", "Sacar Console.WriteLine del dominio (devolver texto)", "8 archivos"),
 ("b", "St2 · X1", "Renombrar Calculadora a ConversorUnidades; mover EsDeportivo a Vehiculo con constante con nombre", "Calculadora.cs · VehiculoExtensions.cs:13"),
 ("b", "E2", "Decidir: excepción o método LimitarVelocidad", "Vehiculo.cs:47"),
 ("b", "An1 · T1 · I1 · So4", "Ejercicios de laboratorio: mover a AutoShop.App o a un proyecto de lab cuando dejen de hacer falta", "Reportes.cs · Test.cs · IImprimible.cs"),
]
SEVN = {"a": "Alta", "m": "Media", "b": "Baja"}
plan_rows = "".join(f'<tr><td><span class="sev {s}">{SEVN[s]}</span></td><td style="font-family:SF Mono,Menlo,monospace;font-size:7.4pt;color:var(--ink)">{r}</td><td>{d}</td><td style="font-family:SF Mono,Menlo,monospace;font-size:7pt;color:var(--muted)">{w}</td></tr>' for s, r, d, w in PLAN)
plan = f"""<div class="pagebreak"></div><section style="--c:#14213d"><h2 class="sec">Plan de refactor, por prioridad</h2>
<p class="secsub">El orden importa: primero los tests (T2) para cada fallo de prioridad alta, después el arreglo. Las reglas «Cumple» no aparecen, y tampoco E1 ni St3, resueltas desde la 1.ª edición. De H1 solo queda el residuo que se cierra junto con S1.</p>
<table><tr><th>Prioridad</th><th>Reglas</th><th>Qué hacer</th><th>Dónde</th></tr>{plan_rows}</table>
<div class="src"><b>Cómo se obtuvieron los datos.</b> Las salidas marcadas «Comprobado en AutoShop» son literales: salen de un proyecto de consola que referencia el
<code>AutoShop.Store</code> real, compilado en Release con el SDK 11.0.100 en un Mac ARM64. La 1.ª edición se midió en el commit <code>7b934f8</code> (lección 11);
esta 2.ª edición repitió todos los experimentos en el commit <code>b247ec7</code> (develop tras la lección 36). Las cuentas de St1 varían en cada ejecución (se muestran dos);
el ensamblador se capturó con <code>DOTNET_JitDisasm</code> y el IL de St4 se leyó con <code>MethodBody.GetILAsByteArray()</code>. Los ejemplos de código «lo que no haría»
que no son de AutoShop (H3, P1, X2…) se compilaron y ejecutaron aparte. Ningún archivo del proyecto se modificó para este documento.</div></section>"""

doc = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Lo que no haría · Antipatrones de POO en AutoShop</title><style>{CSS}</style></head>
<body>{cover}<section style="--c:#a3242f">{summary}</section>{body}{plan}</body></html>"""

src = HERE / "lo-que-no-haria.html"
src.write_text(doc, encoding="utf-8")
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={OUT}", src.as_uri()],
               check=True, capture_output=True)
print("ok", OUT, tot, len(ALL))
