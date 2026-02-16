import discord
from discord.ext import commands
import random
import asyncio

# Configuración del bot
intents = discord.Intents.default()
intents.message_content = True
intents.messages = True
bot = commands.Bot(command_prefix='!', intents=intents, help_command=None)

# Base de datos de elementos reciclables
elementos_reciclables = {
    "botella de agua": {
        "nombre": "🍼 Botella de Agua de Plástico (PET)",
        "descripcion": "Las botellas de agua están fabricadas de polietileno tereftalato (PET), un plástico derivado del petróleo. Se producen más de 500 mil millones al año en todo el mundo.",
        "impacto": "Tarda entre 450 y 1,000 años en degradarse. Durante este proceso se fragmenta en microplásticos que contaminan océanos y son ingeridos por animales marinos.",
        "donde_tirar": "📦 **Contenedor AMARILLO** (envases de plástico, latas y briks)",
        "consejos": [
            "Aplasta la botella antes de tirarla para ahorrar espacio",
            "Quita la tapa (también es reciclable) y tírala por separado",
            "Vacía completamente el contenido",
            "Usa botellas reutilizables de acero inoxidable o vidrio",
            "Si la reutilizas, no la uses más de 3-4 veces (puede liberar químicos)"
        ],
        "dato_curioso": "Reciclar una botella de plástico ahorra suficiente energía para mantener una bombilla de 60W encendida durante 6 horas.",
        "color": 0x3498db
    },
    
    "lata de refresco": {
        "nombre": "🥫 Lata de Aluminio",
        "descripcion": "Las latas están hechas de aluminio, un metal ligero extraído de la bauxita. El aluminio es 100% reciclable y puede reciclarse infinitas veces sin perder calidad.",
        "impacto": "Producir aluminio nuevo consume 20 veces más energía que reciclarlo. Una lata tarda 200-500 años en degradarse si se desecha incorrectamente.",
        "donde_tirar": "📦 **Contenedor AMARILLO** (envases de plástico, latas y briks)",
        "consejos": [
            "Enjuaga la lata antes de reciclarla",
            "No es necesario quitar la anilla, se recicla junto con la lata",
            "Aplasta la lata para ahorrar espacio",
            "Reciclar aluminio ahorra un 95% de energía",
            "Una lata reciclada puede convertirse en otra lata en solo 60 días"
        ],
        "dato_curioso": "Si tiraras a la basura una lata de aluminio, aún estaría intacta cuando tus tatara-tatara-tataranietos celebren su cumpleaños.",
        "color": 0xe74c3c
    },
    
    "bolsa de plástico": {
        "nombre": "🛍️ Bolsa de Plástico",
        "descripcion": "Fabricadas con polietileno derivado del petróleo. Se usan 5 billones de bolsas al año en el mundo, con un tiempo de uso promedio de solo 12 minutos.",
        "impacto": "Tardan 100-400 años en degradarse. Son responsables de la muerte de miles de animales marinos que las confunden con medusas y otros alimentos.",
        "donde_tirar": "📦 **Contenedor AMARILLO** (envases de plástico) o llévala al supermercado si tienen punto de recolección",
        "consejos": [
            "Usa bolsas reutilizables de tela",
            "Reutiliza las bolsas plásticas como bolsas de basura",
            "Lleva siempre tu propia bolsa cuando salgas de compras",
            "Una bolsa de tela puede reemplazar 500 bolsas de plástico",
            "Muchas tiendas ahora cobran por bolsas para desincentivar su uso"
        ],
        "dato_curioso": "Se encuentran bolsas de plástico en las partes más profundas del océano, incluso en la Fosa de las Marianas a 11,000 metros de profundidad.",
        "color": 0x9b59b6
    },
    
    "papel": {
        "nombre": "📄 Papel y Cartón",
        "descripcion": "Fabricado a partir de pulpa de madera. Es uno de los materiales más reciclados del mundo y completamente biodegradable.",
        "impacto": "La industria papelera es la quinta que más energía consume. Si proviene de fuentes no sostenibles, contribuye a la deforestación.",
        "donde_tirar": "📘 **Contenedor AZUL** (papel y cartón)",
        "consejos": [
            "No mezcles papel con plástico o restos de comida",
            "El papel puede reciclarse de 5 a 7 veces",
            "Quita grapas, clips y espirales antes de reciclar",
            "Usa ambos lados del papel antes de reciclarlo",
            "Imprime solo cuando sea necesario"
        ],
        "dato_curioso": "Reciclar una tonelada de papel salva 17 árboles, ahorra 7,000 galones de agua y previene 60 libras de contaminación del aire.",
        "color": 0x3498db
    },
    
    "cartón": {
        "nombre": "📦 Cajas de Cartón",
        "descripcion": "El cartón es un material de papel más grueso y resistente. Es altamente reciclable y biodegradable.",
        "impacto": "El cartón se degrada en 2-3 meses. Reciclarlo reduce la tala de árboles y el consumo de agua y energía en su producción.",
        "donde_tirar": "📘 **Contenedor AZUL** (papel y cartón)",
        "consejos": [
            "Aplana las cajas para ahorrar espacio",
            "Quita cintas adhesivas y grapas",
            "El cartón mojado o con grasa no se puede reciclar",
            "Reutiliza cajas para mudanzas o almacenamiento",
            "El cartón reciclado usa un 75% menos de energía que el nuevo"
        ],
        "dato_curioso": "Las cajas de pizza con grasa NO van al contenedor azul, van al orgánico. ¡La grasa arruina el proceso de reciclaje del papel!",
        "color": 0xd4a574
    },
    
    "botella de vidrio": {
        "nombre": "🍾 Botella de Vidrio",
        "descripcion": "Fabricadas de arena, carbonato de sodio y piedra caliza. El vidrio es 100% reciclable infinitas veces sin perder calidad.",
        "impacto": "Tarda más de 4,000 años en degradarse (prácticamente nunca). Sin embargo, es inerte y no libera químicos tóxicos.",
        "donde_tirar": "💚 **Contenedor VERDE** (vidrio)",
        "consejos": [
            "Separa las tapas y corchos (van al amarillo o gris)",
            "No mezcles vidrio con cristal (espejos, vasos) que van al gris",
            "Reutiliza botellas para almacenar alimentos",
            "No es necesario quitar las etiquetas",
            "El vidrio reciclado ahorra 30% de energía"
        ],
        "dato_curioso": "Una botella de vidrio que tires hoy todavía existirá cuando el año 6000 llegue. ¡Recíclala!",
        "color": 0x2ecc71
    },
    
    "tarro de vidrio": {
        "nombre": "🫙 Tarro o Frasco de Vidrio",
        "descripcion": "Los tarros de vidrio se usan para conservas, mermeladas y otros alimentos. Son completamente reciclables y perfectos para reutilizar.",
        "impacto": "Al igual que las botellas, tardan miles de años en degradarse, pero son totalmente reciclables y reutilizables.",
        "donde_tirar": "💚 **Contenedor VERDE** (vidrio)",
        "consejos": [
            "Enjuaga el tarro antes de reciclarlo",
            "Quita la tapa metálica (va al contenedor amarillo)",
            "Reutilízalos para almacenar especias, cereales o como macetas",
            "Son perfectos para llevar comida o bebidas",
            "Los tarros de vidrio pueden esterilizarse y reutilizarse muchas veces"
        ],
        "dato_curioso": "Los tarros de vidrio mantienen los alimentos frescos por más tiempo que los envases de plástico porque no absorben olores ni sabores.",
        "color": 0x27ae60
    },
    
    "lata de conserva": {
        "nombre": "🥫 Lata de Conserva (Atún, Tomate, etc.)",
        "descripcion": "Hechas de hojalata (acero recubierto de estaño) o aluminio. Son completamente reciclables y se usan para conservar alimentos.",
        "impacto": "El acero puede reciclarse infinitas veces. Producir acero nuevo consume el doble de energía que reciclarlo.",
        "donde_tirar": "📦 **Contenedor AMARILLO** (envases de plástico, latas y briks)",
        "consejos": [
            "Enjuaga bien la lata para evitar malos olores",
            "No es necesario quitar la etiqueta de papel",
            "Aplasta la lata si puedes",
            "El imán detecta si es acero (se pega) o aluminio (no se pega)",
            "Las latas de conserva son el envase más reciclado en el mundo"
        ],
        "dato_curioso": "El acero de las latas se puede reciclar para hacer desde nuevas latas hasta vigas de construcción, autos o electrodomésticos.",
        "color": 0x95a5a6
    },
    
    "tetrabrik": {
        "nombre": "📦 Tetrabrik (Leche, Zumo)",
        "descripcion": "Envase multicapa compuesto de cartón (75%), plástico polietileno (20%) y aluminio (5%). Diseñado para conservar líquidos sin refrigeración.",
        "impacto": "Solo el 30% se recicla debido a la complejidad de separar sus capas. Tarda 30-40 años en degradarse.",
        "donde_tirar": "📦 **Contenedor AMARILLO** (envases de plástico, latas y briks)",
        "consejos": [
            "Enjuaga el interior antes de tirarlo",
            "Aplasta el brick para ahorrar espacio",
            "No es necesario quitar la tapa ni la pajita",
            "Prefiere productos en envases de vidrio retornable",
            "El reciclaje separa el cartón del plástico y aluminio"
        ],
        "dato_curioso": "Los tetrabriks reciclados se pueden convertir en muebles, láminas de construcción y hasta tejas para techos.",
        "color": 0xf39c12
    },
    
    "envase de yogur": {
        "nombre": "🥛 Envase de Yogur",
        "descripcion": "Pequeños envases de plástico (generalmente polipropileno o poliestireno) usados para yogures y postres lácteos.",
        "impacto": "Los envases pequeños tienen baja tasa de reciclaje debido a su tamaño. Tardan 100-500 años en degradarse.",
        "donde_tirar": "📦 **Contenedor AMARILLO** (envases de plástico)",
        "consejos": [
            "Enjuaga el envase para quitar restos de yogur",
            "La tapa de aluminio también va al amarillo",
            "Puedes reutilizarlos como macetas pequeñas",
            "Compra yogur en envases grandes de vidrio si es posible",
            "Algunos supermercados tienen máquinas que dan puntos por reciclar"
        ],
        "dato_curioso": "Un español consume una media de 70 yogures al año, generando muchos envases. ¡Reciclarlos marca la diferencia!",
        "color": 0xe8f5e9
    },
    
    "pila": {
        "nombre": "🔋 Pila o Batería",
        "descripcion": "Contienen metales pesados como mercurio, cadmio, níquel y litio. Son consideradas residuos peligrosos por su alta toxicidad.",
        "impacto": "Una sola pila puede contaminar hasta 600,000 litros de agua. Los metales pesados causan daños neurológicos y cáncer.",
        "donde_tirar": "⚠️ **PUNTO LIMPIO o contenedores especiales** en farmacias y supermercados. ¡NUNCA al contenedor normal!",
        "consejos": [
            "Lleva las pilas a puntos de recolección especiales",
            "Usa pilas recargables (se pueden usar hasta 1,000 veces)",
            "Prefiere dispositivos con carga USB o solar",
            "Nunca tires pilas al agua o al campo",
            "Las pilas de botón (relojes) son las más tóxicas"
        ],
        "dato_curioso": "Las pilas recargables ahorran dinero: aunque cuestan más, a largo plazo son 10 veces más baratas que las desechables.",
        "color": 0xf44336
    },
    
    "móvil": {
        "nombre": "📱 Teléfono Móvil / Celular",
        "descripcion": "Los móviles contienen materiales valiosos (oro, plata, cobre) y también peligrosos (litio, cobalto, plomo). Son considerados residuos electrónicos (e-waste).",
        "impacto": "Solo el 20% de los móviles se recicla correctamente. Contienen hasta 50 elementos de la tabla periódica, algunos muy tóxicos.",
        "donde_tirar": "⚠️ **PUNTO LIMPIO** o tiendas de electrónica que reciben móviles viejos. ¡NUNCA a la basura normal!",
        "consejos": [
            "Antes de reciclarlo, borra todos tus datos personales",
            "Si funciona, dónalo o véndelo de segunda mano",
            "Algunas tiendas dan descuentos al entregar el móvil viejo",
            "Guarda los cargadores y accesorios para reciclarlos también",
            "De un móvil se pueden recuperar hasta 24 gramos de oro por tonelada"
        ],
        "dato_curioso": "En el mundo hay más teléfonos móviles que personas, pero menos del 20% se recicla. ¡Los cajones tienen más oro que algunas minas!",
        "color": 0x607d8b
    },
    
    "bombilla": {
        "nombre": "💡 Bombilla / Foco",
        "descripcion": "Las bombillas LED y de bajo consumo contienen componentes electrónicos y metales. Las antiguas incandescentes tienen tungsteno y vidrio.",
        "impacto": "Las bombillas de bajo consumo contienen pequeñas cantidades de mercurio. Las LED son menos tóxicas pero contienen componentes electrónicos.",
        "donde_tirar": "⚠️ **PUNTO LIMPIO** o contenedores especiales en ferreterías. ¡NO al contenedor de vidrio!",
        "consejos": [
            "Las LED son las más eficientes y duran hasta 25,000 horas",
            "Envuelve la bombilla rota en papel para evitar cortes",
            "Nunca tires bombillas al contenedor verde (vidrio)",
            "Reemplaza las viejas incandescentes por LED",
            "Una LED ahorra hasta un 80% de energía vs incandescente"
        ],
        "dato_curioso": "Si cambias 5 bombillas incandescentes a LED, ahorrarás unos 75€ al año en electricidad. ¡Y duran hasta 25 años!",
        "color": 0xffc107
    },
    
    "colilla": {
        "nombre": "🚬 Colilla de Cigarrillo",
        "descripcion": "Las colillas están hechas de acetato de celulosa (un tipo de plástico) y contienen más de 7,000 químicos tóxicos. Son el residuo más común en playas y calles.",
        "impacto": "Una colilla puede contaminar hasta 50 litros de agua dulce. Se tiran 4.5 billones de colillas al año en el mundo.",
        "donde_tirar": "🗑️ **Contenedor GRIS** (resto/basura) o mejor aún, usa ceniceros especiales. Existen puntos de reciclaje especiales en algunas ciudades.",
        "consejos": [
            "Usa ceniceros portátiles para no tirarlas al suelo",
            "Nunca las tires por la ventana del coche o en la naturaleza",
            "Los filtros tardan 1-10 años en degradarse",
            "Algunas ciudades tienen programas de reciclaje de colillas",
            "Lo mejor para la salud y el ambiente: dejar de fumar"
        ],
        "dato_curioso": "Las colillas son el residuo más recogido en las limpiezas de playas del mundo, representando el 30% de toda la basura marina.",
        "color": 0x8d6e63
    },
    
    "chicle": {
        "nombre": "🍬 Chicle / Goma de Mascar",
        "descripcion": "Los chicles modernos están hechos de polímeros sintéticos (plástico) en lugar de goma natural. Contienen azúcares y saborizantes artificiales.",
        "impacto": "Tardan 5-25 años en degradarse. Limpiar chicles pegados en las calles cuesta millones a las ciudades anualmente.",
        "donde_tirar": "🗑️ **Contenedor GRIS** (resto/basura). Envuélvelo en papel antes.",
        "consejos": [
            "NUNCA lo pegues en la calle, banco o debajo de mesas",
            "Envuélvelo siempre en papel antes de tirarlo",
            "Existen chicles biodegradables hechos de goma natural",
            "Limpiar un chicle de la acera cuesta hasta 1€",
            "En Singapur los chicles están prohibidos por este problema"
        ],
        "dato_curioso": "En el Reino Unido se gastan más de 60 millones de libras al año solo en limpiar chicles de las calles.",
        "color": 0xffb6c1
    },
    
    "pañal": {
        "nombre": "👶 Pañal Desechable",
        "descripcion": "Compuestos de celulosa, plásticos, polímeros superabsorbentes y adhesivos. Un bebé usa aproximadamente 6,000 pañales en sus primeros años.",
        "impacto": "Representan el 3-4% de todos los residuos domésticos. Tardan 200-500 años en degradarse. No se pueden reciclar por su contenido orgánico.",
        "donde_tirar": "🗑️ **Contenedor GRIS** (resto/basura). En algunas ciudades van al marrón (orgánico).",
        "consejos": [
            "Considera pañales de tela reutilizables (lavables cientos de veces)",
            "Existen pañales ecológicos más biodegradables",
            "Vacía los residuos sólidos en el inodoro antes de tirar el pañal",
            "Los pañales de tela ahorran hasta 1,500€ por bebé",
            "Un pañal de tela puede usarse en varios hijos"
        ],
        "dato_curioso": "En España se tiran más de 900 millones de pañales al año. Eso equivale a llenar el estadio Santiago Bernabéu 12 veces.",
        "color": 0xfffacd
    },
    
    "neumático": {
        "nombre": "🚗 Neumático / Llanta",
        "descripcion": "Hechos de caucho vulcanizado, acero y fibras sintéticas. Se desechan cerca de 1,000 millones de neumáticos al año en el mundo.",
        "impacto": "Tardan 500-600 años en degradarse. Si se queman, liberan sustancias altamente tóxicas y cancerígenas.",
        "donde_tirar": "⚠️ **Talleres de neumáticos o PUNTO LIMPIO**. ¡NUNCA al contenedor normal o en la naturaleza!",
        "consejos": [
            "Los talleres están obligados a recoger neumáticos viejos gratuitamente",
            "Se reciclan para hacer asfalto, superficies deportivas y suelas",
            "Mantén la presión correcta para que duren más",
            "Rota los neumáticos cada 10,000 km para alargar su vida",
            "Un neumático reciclado puede convertirse en combustible"
        ],
        "dato_curioso": "Los neumáticos reciclados se usan para hacer pistas de atletismo, parques infantiles y hasta carreteras que duran más y hacen menos ruido.",
        "color": 0x000000
    },
    
    "aceite de cocina": {
        "nombre": "🫒 Aceite de Cocina Usado",
        "descripcion": "El aceite vegetal usado es altamente contaminante para el agua. Un litro de aceite puede contaminar hasta 1,000 litros de agua.",
        "impacto": "Vertido por el fregadero, obstruye tuberías y contamina ríos y mares. Dificulta el tratamiento de aguas residuales.",
        "donde_tirar": "⚠️ **PUNTO LIMPIO** o contenedores especiales de aceite usado. ¡NUNCA por el fregadero!",
        "consejos": [
            "Guarda el aceite en una botella de plástico cerrada",
            "Llévalo al punto limpio cuando esté llena",
            "Se puede reciclar para hacer biodiesel y jabón",
            "Usa papel de cocina para limpiar el exceso antes de lavar",
            "Filtra y reutiliza el aceite de freír hasta 3 veces"
        ],
        "dato_curioso": "Con 1 litro de aceite usado reciclado se puede producir casi 1 litro de biodiesel para motores.",
        "color": 0xdaa520
    },
    
    "medicamento": {
        "nombre": "💊 Medicamentos Caducados",
        "descripcion": "Los medicamentos contienen principios activos que pueden ser tóxicos para el medio ambiente si se desechan incorrectamente.",
        "impacto": "Los fármacos en el agua afectan a peces y otros animales acuáticos. Algunos alteran el sistema hormonal de los animales.",
        "donde_tirar": "⚠️ **PUNTO SIGRE en farmacias**. ¡NUNCA al inodoro, fregadero o basura normal!",
        "consejos": [
            "Lleva los medicamentos caducados a cualquier farmacia",
            "Incluye los envases y prospectos",
            "No tires medicamentos por el inodoro o lavabo",
            "Los puntos SIGRE están en todas las farmacias de España",
            "Se recicla el 100% de los medicamentos entregados"
        ],
        "dato_curioso": "En España se recogen más de 5,000 toneladas de medicamentos al año gracias al sistema SIGRE, evitando contaminar el agua.",
        "color": 0xff4444
    },
    
    "ropa": {
        "nombre": "👕 Ropa y Textiles",
        "descripcion": "La industria textil es la segunda más contaminante del mundo. Se producen 92 millones de toneladas de residuos textiles al año.",
        "impacto": "El 85% de la ropa termina en vertederos o incinerada. Los textiles sintéticos liberan microplásticos al lavarse.",
        "donde_tirar": "♻️ **Contenedores de ropa usada** o dona a organizaciones benéficas. ¡NUNCA al contenedor normal si está en buen estado!",
        "consejos": [
            "Dona la ropa en buen estado a ONGs o contenedores textiles",
            "Ropa rota: úsala como trapos de limpieza",
            "Compra ropa de segunda mano o intercambia con amigos",
            "Repara y arregla tu ropa en lugar de tirarla",
            "Prefiere materiales naturales (algodón, lino) sobre sintéticos"
        ],
        "dato_curioso": "Se necesitan 2,700 litros de agua para hacer una camiseta de algodón. ¡Usa tu ropa el mayor tiempo posible!",
        "color": 0xff69b4
    },
    
    "tapón de corcho": {
        "nombre": "🍷 Tapón de Corcho Natural",
        "descripcion": "Los tapones de corcho provienen de la corteza del alcornoque, un árbol que no se tala para obtener el corcho. Es 100% natural y biodegradable.",
        "impacto": "El corcho es uno de los materiales más sostenibles. Los alcornocales absorben CO2 y ayudan a combatir el cambio climático.",
        "donde_tirar": "♻️ **Contenedores especiales de corcho** (en algunos supermercados) o **COMPOST**. También válido en el gris.",
        "consejos": [
            "Busca contenedores especiales de corcho en supermercados",
            "Se reciclan para hacer suelos, aislantes y manualidades",
            "Reutilízalos para decoración o proyectos DIY",
            "Prefiere vinos con corcho natural vs tapón sintético",
            "Los tapones de corcho son biodegradables (3-6 meses)"
        ],
        "dato_curioso": "España y Portugal producen el 80% del corcho mundial. Los alcornocales españoles absorben 4.8 millones de toneladas de CO2 al año.",
        "color": 0xd2691e
    },
    
    "electrodoméstico": {
        "nombre": "🏠 Electrodoméstico",
        "descripcion": "Neveras, lavadoras, microondas, etc. Contienen metales valiosos, plásticos y también sustancias peligrosas como gases refrigerantes y aceites.",
        "impacto": "Mal gestionados, liberan gases que destruyen la capa de ozono. Sin embargo, son muy valiosos para el reciclaje de materiales.",
        "donde_tirar": "⚠️ **PUNTO LIMPIO** o servicio de recogida gratuito al comprar uno nuevo. ¡NUNCA en la calle!",
        "consejos": [
            "Al comprar uno nuevo, la tienda debe recoger el viejo gratis",
            "Llama al ayuntamiento para recogida gratuita a domicilio",
            "Se recupera hasta el 95% de sus materiales",
            "Si funciona, dónalo o véndelo de segunda mano",
            "Los frigoríficos requieren tratamiento especial por los gases"
        ],
        "dato_curioso": "De una lavadora se pueden recuperar 45 kg de hierro, 2 kg de cobre, 1 kg de aluminio y 20 kg de plástico reciclable.",
        "color": 0x9e9e9e
    }
}

# Emojis para los contenedores
contenedores_info = {
    "amarillo": {
        "emoji": "📦",
        "descripcion": "Envases de plástico, latas metálicas y briks",
        "ejemplos": "Botellas de plástico, latas de refresco, tetrabriks, envases de yogur, bolsas de plástico, film transparente, bandejas de corcho blanco, tapas y tapones de plástico"
    },
    "azul": {
        "emoji": "📘",
        "descripcion": "Papel y cartón",
        "ejemplos": "Periódicos, revistas, cajas de cartón, papel de envolver, bolsas de papel, folios, sobres (sin ventanilla de plástico), cuadernos sin espiral"
    },
    "verde": {
        "emoji": "💚",
        "descripcion": "Envases de vidrio",
        "ejemplos": "Botellas de vidrio, tarros, frascos. NO cristal de ventanas, espejos o vasos de cristalería"
    },
    "marrón": {
        "emoji": "🟤",
        "descripcion": "Residuos orgánicos (no en todas las ciudades)",
        "ejemplos": "Restos de comida, cáscaras de frutas y verduras, posos de café, bolsitas de té, papel de cocina sucio, servilletas usadas"
    },
    "gris": {
        "emoji": "🗑️",
        "descripcion": "Resto / Basura general",
        "ejemplos": "Todo lo que no va en otros contenedores: pañales, compresas, bastoncillos, cepillos de dientes, chicles, colillas"
    }
}

@bot.event
async def on_ready():
    print(f'✅ Bot conectado como {bot.user}')
    print(f'📚 {len(elementos_reciclables)} elementos en la base de datos')
    print('🤖 Bot de reciclaje listo para ayudar!')

@bot.event
async def on_message(message):
    # Ignorar mensajes del propio bot
    if message.author == bot.user:
        return
    
    # Ignorar si es un comando
    if message.content.startswith('!'):
        await bot.process_commands(message)
        return
    
    # Buscar elementos mencionados en el mensaje
    mensaje_lower = message.content.lower()
    elemento_encontrado = False
    
    for clave, datos in elementos_reciclables.items():
        # Buscar coincidencias exactas o parciales
        palabras_clave = clave.split()
        if clave in mensaje_lower or all(palabra in mensaje_lower for palabra in palabras_clave):
            # Crear embed con la información
            embed = discord.Embed(
                title=datos["nombre"],
                description=datos["descripcion"],
                color=datos["color"]
            )
            
            embed.add_field(
                name="⚠️ Impacto Ambiental",
                value=datos["impacto"],
                inline=False
            )
            
            embed.add_field(
                name="🗑️ ¿Dónde tirarlo?",
                value=datos["donde_tirar"],
                inline=False
            )
            
            # Mostrar hasta 3 consejos
            consejos_texto = "\n".join([f"• {consejo}" for consejo in datos["consejos"][:3]])
            embed.add_field(
                name="💡 Consejos",
                value=consejos_texto,
                inline=False
            )
            
            embed.add_field(
                name="🌟 Dato Curioso",
                value=datos["dato_curioso"],
                inline=False
            )
            
            embed.set_footer(text="🌍 Juntos podemos cuidar nuestro planeta • Usa !ayuda para más comandos")
            
            await message.channel.send(embed=embed)
            elemento_encontrado = True
            break  # Solo responder al primer elemento encontrado
    
    # Procesar comandos de todas formas
    await bot.process_commands(message)

@bot.command(name='lista')
async def lista_elementos(ctx):
    """Muestra todos los elementos reciclables disponibles"""
    embed = discord.Embed(
        title="♻️ Lista de Elementos Reciclables",
        description="Menciona cualquiera de estos elementos en el chat para obtener información:\n\n",
        color=0x2ecc71
    )
    
    # Dividir en grupos más pequeños para evitar límites de Discord
    elementos_list = list(elementos_reciclables.keys())
    grupos = 3
    elementos_por_grupo = (len(elementos_list) + grupos - 1) // grupos
    
    for i in range(grupos):
        inicio = i * elementos_por_grupo
        fin = min((i + 1) * elementos_por_grupo, len(elementos_list))
        grupo_elementos = elementos_list[inicio:fin]
        
        if grupo_elementos:
            valor = "\n".join([f"• {elem.title()}" for elem in grupo_elementos])
            embed.add_field(
                name=f"📋 Grupo {i+1}",
                value=valor,
                inline=True
            )
    
    embed.set_footer(text=f"Total: {len(elementos_reciclables)} elementos | Escribe el nombre de cualquier elemento")
    
    await ctx.send(embed=embed)

@bot.command(name='contenedores')
async def info_contenedores(ctx):
    """Información sobre los diferentes contenedores de reciclaje"""
    embed = discord.Embed(
        title="🗑️ Guía de Contenedores de Reciclaje",
        description="Aprende qué va en cada contenedor",
        color=0x3498db
    )
    
    for nombre, info in contenedores_info.items():
        embed.add_field(
            name=f"{info['emoji']} Contenedor {nombre.title()}",
            value=f"**{info['descripcion']}**\n{info['ejemplos']}",
            inline=False
        )
    
    embed.set_footer(text="♻️ Recuerda: Cuando dudes, busca el elemento específico")
    
    await ctx.send(embed=embed)

@bot.command(name='quiz')
async def quiz_reciclaje(ctx):
    """Test de reciclaje aleatorio"""
    try:
        elemento = random.choice(list(elementos_reciclables.values()))
        
        # Extraer el tipo de contenedor de la descripción
        contenedor = "desconocido"
        if "AMARILLO" in elemento["donde_tirar"]:
            contenedor = "amarillo 📦"
        elif "AZUL" in elemento["donde_tirar"]:
            contenedor = "azul 📘"
        elif "VERDE" in elemento["donde_tirar"]:
            contenedor = "verde 💚"
        elif "MARRÓN" in elemento["donde_tirar"] or "MARRON" in elemento["donde_tirar"]:
            contenedor = "marrón 🟤"
        elif "GRIS" in elemento["donde_tirar"]:
            contenedor = "gris 🗑️"
        elif "PUNTO LIMPIO" in elemento["donde_tirar"]:
            contenedor = "punto limpio ⚠️"
        
        embed = discord.Embed(
            title="🎯 Quiz de Reciclaje",
            description=f"**¿En qué contenedor va esto?**\n\n{elemento['nombre']}",
            color=0xe74c3c
        )
        
        # Limitar la pista a 200 caracteres
        pista = elemento["descripcion"]
        if len(pista) > 200:
            pista = pista[:197] + "..."
        
        embed.add_field(
            name="💡 Pista",
            value=pista,
            inline=False
        )
        
        embed.set_footer(text="Escribe !respuesta para ver la respuesta")
        
        await ctx.send(embed=embed)
        
        # Guardar la respuesta en el bot
        if not hasattr(bot, 'quiz_respuestas'):
            bot.quiz_respuestas = {}
        bot.quiz_respuestas[ctx.channel.id] = contenedor
        
    except Exception as e:
        await ctx.send(f"❌ Error al generar el quiz: {str(e)}")

@bot.command(name='respuesta')
async def mostrar_respuesta(ctx):
    """Muestra la respuesta del último quiz"""
    if hasattr(bot, 'quiz_respuestas') and ctx.channel.id in bot.quiz_respuestas:
        respuesta = bot.quiz_respuestas[ctx.channel.id]
        await ctx.send(f"✅ **Respuesta correcta:** Contenedor **{respuesta}**")
    else:
        await ctx.send("❌ No hay ningún quiz activo en este canal. Usa `!quiz` para empezar uno.")

@bot.command(name='ayuda')
async def ayuda(ctx):
    """Muestra todos los comandos disponibles"""
    embed = discord.Embed(
        title="🤖 Bot de Reciclaje - Comandos",
        description="Aquí está todo lo que puedo hacer:",
        color=0x9b59b6
    )
    
    embed.add_field(
        name="💬 Detección Automática",
        value="Simplemente menciona cualquier elemento reciclable en tu mensaje (ej: 'tengo una botella de agua') y te daré información completa",
        inline=False
    )
    
    embed.add_field(
        name="!lista",
        value="Muestra todos los elementos disponibles en la base de datos",
        inline=False
    )
    
    embed.add_field(
        name="!contenedores",
        value="Información sobre cada tipo de contenedor de reciclaje",
        inline=False
    )
    
    embed.add_field(
        name="!quiz",
        value="Test aleatorio para aprender sobre reciclaje de forma divertida",
        inline=False
    )
    
    embed.add_field(
        name="!respuesta",
        value="Muestra la respuesta del último quiz",
        inline=False
    )
    
    embed.add_field(
        name="!ayuda",
        value="Muestra este mensaje",
        inline=False
    )
    
    embed.set_footer(text="🌍 Creado para ayudar al planeta, un residuo a la vez")
    
    await ctx.send(embed=embed)

# ========================================
# INSTRUCCIONES PARA EJECUTAR EL BOT
# ========================================
"""
IMPORTANTE: Para ejecutar este bot necesitas:

1. Instalar discord.py:
   pip install discord.py

2. Crear un bot en Discord Developer Portal:
   - Ve a: https://discord.com/developers/applications
   - Crea una "New Application"
   - Ve a la pestaña "Bot" y crea un bot
   - Copia el TOKEN del bot
   - En "Privileged Gateway Intents" activa "MESSAGE CONTENT INTENT"

3. Invitar el bot a tu servidor:
   - En la sección OAuth2 > URL Generator
   - Selecciona: bot
   - Permisos: Send Messages, Embed Links, Read Messages
   - Copia la URL generada y ábrela en tu navegador

4. Reemplaza 'TU_TOKEN_AQUI' abajo con tu token real

5. Ejecuta este archivo:
   python bot_reciclaje.py

6. En Discord, prueba:
   - Escribe "botella de agua" en cualquier canal
   - Usa !lista para ver todos los elementos
   - Usa !contenedores para info de contenedores
   - Usa !quiz para un test divertido
   - Usa !ayuda para ver todos los comandos
"""

# COLOCA TU TOKEN AQUÍ
TOKEN = ''

if __name__ == '__main__':
    if TOKEN == 'TU_TOKEN_AQUI':
        print("=" * 60)
        print("❌ ERROR: Debes reemplazar 'TU_TOKEN_AQUI' con tu token real")
        print("=" * 60)
        print("\n📖 INSTRUCCIONES:")
        print("1. Ve a: https://discord.com/developers/applications")
        print("2. Crea una aplicación y añade un bot")
        print("3. Copia el TOKEN del bot")
        print("4. Reemplaza 'TU_TOKEN_AQUI' en este archivo")
        print("5. Activa 'MESSAGE CONTENT INTENT' en el portal")
        print("\n💡 Más detalles en el archivo README.md")
        print("=" * 60)
    else:
        try:
            print("🚀 Iniciando bot...")
            print("⏳ Conectando con Discord...")
            bot.run(TOKEN)
        except discord.LoginFailure:
            print("\n❌ ERROR: Token inválido")
            print("Verifica que copiaste el token correctamente")
        except Exception as e:
            print(f"\n❌ ERROR: {str(e)}")
            print("\n💡 Posibles soluciones:")
            print("1. Verifica tu conexión a internet")
            print("2. Asegúrate de haber instalado discord.py: pip install discord.py")
            print("3. Revisa que el token sea correcto")