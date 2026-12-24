"""Vocabulary of this run through db.py: (key, ref, phrase, section, quote, outcome, target, extra). EX = names a held term (extra = alias type); V = new provision; P = new parameter; NO = not ours. Resumable: term_ids.json."""
from lib import *
from quotes import where, n, raw
E, L, K = "REF-01028", "REF-01178", "REF-01179"
URL = {E: "https://www.boe.es/buscar/pdf/2021/BOE-A-2021-13488-consolidado.pdf", L: "https://www.abcb.gov.au/sites/default/files/resources/2023/Livable-Housing-Design-Standard-2022-1.3.pdf"}
def V(d, dom, why, *dis, dec="A provision, present or absent or described by how it is made; it is not one quantity."): return dict(definition=d, domain=dom, why=why, distinct=dis, decline=dec)
def P(d, dom, why, *dis): return dict(definition=d, domain=dom, why=why, distinct=dis)
S1, NW, BR = "SYNONYM", "NARROWER", "BROADER"
T = [
 # the Spanish order: new
 ("seat", E, "plano de asiento", "art. 26.1 a)", "Dispondrán de un diseño ergonómico con el plano de asiento de una profundidad entre 40 y 45 cm, y una altura entre 40 y 45 cm.", "P", "dimensions of a seat", P("Height, depth or width of the seat of a bench, or depth or width of a seat in a shower or changing room. The height of a shower seat has its own entry.", "furniture", "The shower seat height (TERM-287) and the transfer height (TERM-371) are heights onto which a person moves over; this is the size of the seat a person rests on.", "TERM-287", "TERM-371", "TERM-052")),
 ("back", E, "respaldo con altura", "art. 26.1 b)", "Tendrán reposabrazos y un respaldo con altura mínima de 45 cm formando un ángulo máximo de 105° con el plano del asiento.", "P", "bench backrest height", P("Height of the backrest of a bench or seat above the seat.", "furniture", "The back support (TERM-383) and the toilet backrest (TERM-293) are provisions; the toilet backrest distance (TERM-182) is a depth.", "TERM-383", "TERM-293", "TERM-182")),
 ("guard", E, "barandillas", "art. 30.2", "En los desniveles cuya diferencia de cota sea mayor de 55 cm, o que presenten riesgo de caídas, se utilizarán barandillas que reunirán las siguientes características:", "P", "guard height", P("Height of the top of a guard or fence, which keeps people from falling or from entering, above the floor or the line of the steps.", "circulation", "The handrail height (TERM-115) is of the rail a hand holds; the edge protection height (TERM-119) of a low kerb that stops a wheel; the parapet (TERM-186) is a wall below a window or balcony.", "TERM-115", "TERM-119", "TERM-186")),
 ("gapbar", E, "aberturas y los espacios libres entre elementos verticales", "art. 30.2 c)", "Las aberturas y los espacios libres entre elementos verticales no superarán los 10 cm.", "P", "opening in a guard", P("Clear width of the openings between the bars of a guard.", "circulation", "The grating opening width (TERM-122) is in a floor.", "TERM-122")),
 ("fence", E, "barandillas de protección", "art. 14.5", "En caso de existir desniveles laterales a uno o ambos lados de la rampa se colocarán barandillas de protección y zócalos.", "V", "guard along a drop", V("A railing beside a ramp, stair or path where the ground falls away.", "circulation", "The barrier before a descending stair (TERM-390) stands across the way; the handrail (TERM-134) is to hold.", "TERM-390", "TERM-134")),
 ("rest", E, "áreas de descanso a lo largo del mismo en intervalos", "art. 7.3", "deberán preverse áreas de descanso a lo largo del mismo en intervalos no superiores a 50 m.", "P", "interval between rest places", P("Length of a route after which a place to sit and rest is provided.", "circulation", "The interval between passing places (TERM-188) is for wheelchairs to pass; rest point seating (TERM-052) is the provision.", "TERM-188", "TERM-052")),
 ("guide", E, "franja-guía longitudinal de pavimento táctil indicador direccional", "art. 46.1", "su desarrollo deberá señalizarse mediante una franja-guía longitudinal de pavimento táctil indicador direccional de 40 cm de anchura comprendida en el itinerario peatonal accesible.", "P", "tactile guide strip width", P("Width of a strip of ribbed paving that a blind person follows with cane or foot.", "wayfinding", "The tactile field at a stair (TERM-176) lies across the way as a warning; the indicator (TERM-010) is the provision.", "TERM-176", "TERM-010", "TERM-120")),
 ("warn", E, "fondo de pavimento táctil indicador de advertencia", "art. 46.3 a)", "una franja de entre 60 y 120 cm de fondo de pavimento táctil indicador de advertencia a lo largo de la línea de encuentro entre el vado y la calzada.", "P", "depth of a tactile strip at a crossing or lift", P("Depth, in the direction of travel, of the paving to be felt before a road, at the door of a lift or where guide strips meet.", "wayfinding", "The depth of the tactile field at a stair (TERM-176) is at steps and ramps.", "TERM-176")),
 ("island", E, "longitud mínima de la isleta", "art. 22.2", "En todo caso la longitud mínima de la isleta en el sentido de la marcha será de 1,80 m.", "P", "length of a refuge island", P("Length of a refuge island in the direction in which people cross, or of the level part of it.", "circulation", "The refuge island (TERM-197) is the provision.", "TERM-197")),
 ("boll", E, "bolardos", "art. 29", "Los bolardos instalados en las zonas de uso peatonal se ubicarán de forma alineada, tendrán una altura situada entre 0,75 y 1,00 m, un ancho o diámetro mínimo de 10 cm y un diseño redondeado y sin aristas.", "P", "dimensions of a bollard", P("Height or width of a post that keeps vehicles off a footway.", "circulation", "The post or bollard that marks a crossing (TERM-338) is a provision for finding it.", "TERM-338")),
 ("help", E, "sistema de llamada de auxilio", "art. 34.3 g)", "Poseerán un sistema de llamada de auxilio que pueda ser accionado con facilidad desde cualquier punto del interior del aseo.", "V", "help call in a toilet room", V("A button or cord in a toilet or changing room with which a person who has fallen or cannot get out calls for help.", "bathroom", "The pull cords of a care line (TERM-318) are in a home.", "TERM-318")),
 ("esc", E, "andenes móviles", "art. 17.1", "Los andenes móviles y las escaleras mecánicas no forman parte de los itinerarios peatonales accesibles, pero se consideran elementos complementarios a ellos.", "V", "moving walkway or escalator", V("A moving walkway or escalator beside an accessible way.", "circulation", "The step-free alternative to stairs (TERM-140) is a ramp or lift.", "TERM-140", "TERM-198")),
 ("lalarm", E, "sistema de alarma", "art. 16.6", "La cabina dispondrá de un sistema de alarma que pueda ser utilizado por todas las personas.", "V", "alarm in a lift", V("The device in a lift car with which a person who is stuck calls for help.", "circulation", "The visual fire alarm (TERM-013) warns; the help call in a toilet is in a toilet room.", "TERM-013", "TERM-014")),
 ("works", E, "itinerario peatonal accesible alternativo", "art. 39.1", "Cuando las obras no permitan mantener las condiciones del itinerario peatonal accesible habitual se dispondrá de un itinerario peatonal accesible alternativo, debidamente señalizado,", "V", "accessible way round building works", V("A way that disabled people can use while works block the usual one, with barriers that can be seen and found by cane.", "circulation", "The footway free of obstacles (TERM-237) is the lasting state.", "TERM-237", "TERM-048")),
 ("beach", E, "puntos accesibles", "art. 9.1", "Los tramos urbanos de las playas deberán disponer de puntos accesibles en función de sus características físicas y la frecuencia de uso,", "V", "accessible place on a beach", V("A place on a beach reached by a firm path, with toilet, changing room, shower and room to move over to a bathing aid.", "circulation", "No term held is about beaches.")),
 ("play", E, "sectores de juegos infantiles", "art. 8.2", "Se garantizará el acceso a los sectores de juegos infantiles y de ejercicios, así como a cada elemento con criterios de accesibilidad universal, desde un itinerario peatonal accesible", "V", "play and exercise equipment usable by disabled people", V("Play or exercise equipment outdoors that disabled children and adults can reach and use.", "circulation", "No term held is about play equipment.")),
 # the Spanish order: held
 ("ip", E, "itinerario peatonal accesible", "art. 5.2", "Todo itinerario peatonal accesible deberá cumplir los siguientes requisitos:", "EX", "TERM-048", NW),
 ("anch", E, "anchura libre de paso", "art. 5.2 b)", "En todo su desarrollo poseerá una anchura libre de paso no inferior a 1,80 m,", "EX", "TERM-002", S1),
 ("alt", E, "altura libre de paso", "art. 5.2 c)", "En todo su desarrollo poseerá una altura libre de paso no inferior a 2,20 m.", "EX", "TERM-061", S1),
 ("ptr", E, "pendiente transversal", "art. 5.2 f)", "La pendiente transversal máxima será del 2%.", "EX", "TERM-117", S1),
 ("resalte", E, "resaltes", "art. 11.1", "Su colocación asegurará su continuidad y la inexistencia de resaltes de altura superior a 4 mm,", "EX", "TERM-402", S1),
 ("resb", E, "resbaladicidad", "art. 11.1", "cumplirá con la exigencia de resbaladicidad para los suelos en zonas exteriores", "EX", "TERM-263", BR),
 ("rej", E, "rejillas", "art. 12.1", "Las rejillas, tapas de instalación y alcorques ubicados en las zonas de uso peatonal", "EX", "TERM-138", S1),
 ("rampa", E, "rampas", "art. 14.1", "Se entiende por rampas vinculadas a un itinerario peatonal accesible los planos inclinados con pendiente superior al 6%", "EX", "TERM-089", S1),
 ("long", E, "longitud máxima en proyección horizontal", "art. 14.2 b)", "La longitud máxima en proyección horizontal será de 9,00 m.", "EX", "TERM-091", S1),
 ("rell", E, "rellanos", "art. 14.3", "Los rellanos situados entre tramos de una rampa sin cambio de dirección tendrán el mismo ancho que ésta y una profundidad mínima de 1,50 m.", "EX", "TERM-092", S1),
 ("pasa", E, "pasamanos", "art. 14.5", "Se colocarán pasamanos a ambos lados de la rampa.", "EX", "TERM-134", S1),
 ("zoc", E, "zócalos laterales", "art. 30.5", "se colocarán zócalos laterales de 10 cm de altura mínima.", "EX", "TERM-119", NW),
 ("esca", E, "escaleras", "art. 15.1", "Las escaleras no forman parte de los itinerarios peatonales accesibles,", "EX", "TERM-198", S1),
 ("huella", E, "huella", "art. 15.3 a)", "La huella medirá 28 cm como mínimo", "EX", "TERM-206", S1),
 ("contra", E, "contrahuella", "art. 15.3 a)", "y la contrahuella 13 cm como mínimo y 17,5 cm como máximo.", "EX", "TERM-207", S1),
 ("tabica", E, "tabica", "art. 15.3 b)", "No se admitirán escalones con discontinuidades en la huella o sin pieza de tabica,", "EX", "TERM-135", S1),
 ("bocel", E, "bocel", "art. 15.3 e)", "No se admitirá bocel.", "EX", "TERM-116", S1),
 ("asc", E, "ascensores vinculados a un itinerario peatonal accesible", "art. 46.2 b)", "En ascensores vinculados a un itinerario peatonal accesible se colocarán franjas de pavimento táctil indicador de tipo direccional frente a la puerta del ascensor,", "EX", "TERM-014", NW),
 ("cab", E, "dimensiones mínimas en el interior de la cabina", "art. 16.2", "Las dimensiones mínimas en el interior de la cabina se calcularán según el número y la posición de las puertas", "EX", "TERM-356", S1),
 ("sensor", E, "sensor de cierre", "art. 16.3", "contarán con un sensor de cierre en toda la altura del lateral.", "EX", "TERM-382", S1),
 ("espejo", E, "espejo", "art. 16.3", "El ascensor dispondrá de un espejo o dispositivo funcionalmente equivalente, que facilite la visión en el desembarque.", "EX", "TERM-361", S1),
 ("relieve", E, "alto relieve y braille", "art. 16.5", "contarán con indicación en alto relieve y braille.", "EX", "TERM-221", S1),
 ("bucle", E, "bucle de inducción magnética", "art. 16.6", "Así mismo contará con un bucle de inducción magnética convenientemente señalizado.", "EX", "TERM-006", S1),
 ("vado", E, "vados peatonales", "art. 20.1", "El diseño y ubicación de los vados peatonales se resolverá mediante uno, dos o tres planos inclinados,", "EX", "TERM-335", BR),
 ("isl", E, "isleta de refugio", "art. 22.4", "Será preciso instalar una isleta de refugio intermedia,", "EX", "TERM-197", S1),
 ("sem", E, "avisador acústico", "art. 23.2", "dispondrán de avisador acústico que emita una señal de cruce", "EX", "TERM-336", NW),
 ("flecha", E, "flecha en sobre relieve", "art. 23.2 b)", "se dispondrá de una flecha en sobre relieve y con contraste de color, de 4 cm de longitud mínima,", "EX", "TERM-337", S1),
 ("fase", E, "duración mínima de la fase de paso", "art. 23.6", "Los cálculos para establecer la duración mínima de la fase de paso para los peatones", "EX", "TERM-342", S1),
 ("sal", E, "salientes que vuelen", "art. 25 b)", "careciendo entre 0,40 y 2,20 m de altura, de salientes que vuelen más de 15 cm y que presenten riesgo de impacto.", "EX", "TERM-242", S1),
 ("banco", E, "bancos", "art. 26.1", "Cuando se instalen bancos en las zonas de uso peatonal,", "EX", "TERM-052", NW),
 ("mesa", E, "plano de trabajo", "art. 26.2 a)", "Su plano de trabajo tendrá una anchura de 80 cm como mínimo.", "EX", "TERM-112", BR),
 ("mostr", E, "mostradores de atención al público", "art. 33.4", "Los kioscos y puestos comerciales que cuenten con mostradores de atención al público", "EX", "TERM-226", S1),
 ("tran", E, "espacio lateral de transferencia", "art. 34.3 d)", "El inodoro contará con, al menos, un espacio lateral de transferencia.", "EX", "TERM-168", NW),
 ("inod", E, "asiento a una altura", "art. 34.3 d)", "Dispondrán de un inodoro que tendrá el asiento a una altura entre 45 y 50 cm,", "NO", "Words of the clause and not a name; the height is recorded under the toilet seat height."),
 ("barra", E, "barra de apoyo", "art. 34.3 d)", "Se instalará una barra de apoyo fija en el lateral del inodoro, junto a la pared y una barra de apoyo abatible junto al espacio lateral de transferencia.", "EX", "TERM-008", S1),
 ("duch", E, "asiento con respaldo", "art. 34.3 e)", "Dispondrá de un asiento con respaldo,", "EX", "TERM-383", NW),
 ("plaza", E, "plazas de aparcamiento reservadas", "art. 35.1", "Los principales centros de actividad de las ciudades deberán disponer de plazas de aparcamiento reservadas y diseñadas para su uso", "EX", "TERM-027", S1),
 ("zona", E, "zona de aproximación y transferencia lateral", "art. 35.3", "dispondrán de una zona de aproximación y transferencia lateral de una longitud igual a la de la plaza y un ancho mínimo de 1,50 m.", "EX", "TERM-359", S1),
 ("lf", E, "pautas de lectura fácil", "art. 41.1 a)", "La información seguirá pautas de lectura fácil, siendo concisa y sencilla,", "EX", "TERM-086", NW),
 ("palo", E, "fuentes tipo palo seco", "art. 41.2 a)", "Se utilizarán fuentes tipo palo seco u otras que hayan sido testadas comprobándose su legibilidad.", "EX", "TERM-225", S1),
 ("tam", E, "tamaño de las fuentes", "art. 41.2 b)", "El tamaño de las fuentes estará determinado por la distancia a la que podrá situarse el observador,", "EX", "TERM-098", S1),
 ("band", E, "bandas horizontales opacas", "art. 41.4", "Han de estar señalizadas con dos bandas horizontales opacas, de color vivo y contrastado", "EX", "TERM-253", S1),
 ("maq", E, "maquetas táctiles", "art. 44.2", "Los mapas, planos o maquetas táctiles que se incorporen con la finalidad de ofrecer a las personas con discapacidad visual la información espacial precisa", "EX", "TERM-222", NW),
 ("pti", E, "pavimento táctil indicador", "art. 45.1", "En las zonas de uso peatonal se deberá usar pavimento táctil indicador para orientar, dirigir y advertir a las personas,", "EX", "TERM-010", S1),
 ("fach", E, "línea de fachada", "art. 5.2 a)", "Discurrirá de manera colindante a la línea de fachada o referencia edificada a nivel del suelo.", "EX", "TERM-217", NW),
 ("sim", E, "Símbolo de accesibilidad para la movilidad", "art. 43.1", "se señalizarán permanentemente con el Símbolo de accesibilidad para la movilidad los siguientes espacios:", "EX", "TERM-019", NW),
 # the Australian standard
 ("reinf", L, "area required to be provided with reinforcing", "6.2(2)(a)", "is narrower than the width of the area required to be provided with reinforcing; or", "P", "area required to be provided with reinforcing", P("Height, width or place of the part of a wall made strong enough, when it is built, to take a grab rail later.", "bathroom", "The reinforced wall (TERM-270) is the provision; no measure of it is held.", "TERM-270")),
 ("lpath", L, "Step-free access path", "1.1", "1.1 Step-free access path", "EX", "TERM-048", NW),
 ("lgrad", L, "gradient in the direction of travel", "1.1(2)(a)(ii)", "has a maximum gradient of 1:14 in the direction of travel; and", "NO", "x"),
 ("lcross", L, "crossfall", "1.1(2)(a)(iii)", "if crossfall is provided, has a crossfall not more than 1:40; and", "EX", "TERM-117", S1),
 ("lramp", L, "step ramp", "1.1(5)", "The access path may incorporate one step ramp having a—", "EX", "TERM-089", NW),
 ("lagg", L, "aggregate length of ramping", "1.1(4)(a)", "The aggregate length of ramping (excluding landings) must not be more than—", "EX", "TERM-091", BR),
 ("lpark", L, "unobstructed car parking space", "1.2(1)(a)", "a minimum unobstructed car parking space of 3200 mm wide x 5400 mm long; and", "EX", "TERM-358", BR),
 ("lclear", L, "clear opening width", "2.1(1)", "At least one entrance door to the dwelling must have a minimum clear opening width of 820 mm.", "EX", "TERM-021", S1),
 ("lsill", L, "sill height", "2.2(b)", "have a sill height not more than 5 mm if the lip is rounded or bevelled; or", "EX", "TERM-107", S1),
 ("lland", L, "Landing area", "2.3", "2.3 Landing area", "EX", "TERM-168", NW),
 ("lcorr", L, "Corridor width", "3.3", "3.3 Corridor width", "EX", "TERM-002", S1),
 ("lcirc", L, "circulation space", "4.2(c)", "A clear minimum circulation space of 1200 mm by 900 mm must be provided from the front edge of the toilet pan.", "EX", "TERM-168", NW),
 ("lclw", L, "clear width of not less than 900 mm between the finished surfaces of opposing walls", "4.2(a)", "there must be x side of the toilet pan.", "NO", "x"),
 ("lhob", L, "hobless and step-free entry", "5.2(1)", "At least one shower must have a hobless and step-free entry.", "EX", "TERM-189", S1),
 ("lrei", L, "Reinforcement of bathroom and sanitary compartment walls", "Part 6", "Part 6 Reinforcement of bathroom and sanitary compartment walls", "EX", "TERM-270", NW),
 ("lroof", L, "roof covering", "2.4(c)", "A roof covering an area no smaller than 1200 mm by 1200 mm,", "EX", "TERM-259", NW),
 # the study with wheelchair users
 ("kseat", K, "toilet seat", "Results, 1", "[For me, the toilet seat] is actually a handle,", "V", "toilet seat", V("A toilet seat fixed so that it does not slide when a person leans on it to move over from a wheelchair.", "bathroom", "The raised seat (TERM-239) and the seat that turns (TERM-354) are other seats; the grab bar (TERM-008) is the rail meant for this; the toilet backrest (TERM-293) is behind the back.", "TERM-239", "TERM-354", "TERM-177", "TERM-293")),
 ("kpaper", K, "toilet paper holder/dispenser", "Results, 2", "Toilet paper type and the location of the toilet paper holder/dispenser were discussed in all interviews.", "V", "toilet paper holder", V("Where the toilet paper hangs, and whether it can be taken with one hand by a person who sits and has little balance.", "bathroom", "Toilet paper on the support rails (TERM-309) is one place for it.", "TERM-309")),
 ("kshelf", K, "clean shelf to put equipment on", "Results, 3", "Another bathroom detail important for catheterisation is a clean shelf to put equipment on.", "V", "clean shelf", V("A clean shelf that can be reached from the toilet, for catheters and other things a person needs there.", "bathroom", "The designated storage place (TERM-158) is for things put away.", "TERM-158", "TERM-346")),
 ("kbin", K, "bin to be able to dispose", "Results, 3", "You need a bin to be able to dispose [of a catheter].", "V", "bin", V("A bin that can be reached from the toilet, for used catheters among other things.", "bathroom", "No term held is about a bin in a toilet.")),
 ("ksan", K, "hand sanitisers adjacent to the toilet pan", "Discussion, A", "a need to have hand sanitisers adjacent to the toilet pan and a shelf for catheterisation equipment for safer self-catheterisation.", "V", "hand sanitisers", V("A dispenser of hand sanitiser that can be reached from the toilet.", "bathroom", "The hands-free tap (TERM-241) is at the washbasin.", "TERM-241")),
 ("ksoap", K, "Soap dispensers", "Results, 6", "[Soap dispensers] are usually too high, or they're too far away from the sink.", "V", "Soap dispensers", V("A soap dispenser that can be reached and worked from a wheelchair at the washbasin.", "bathroom", "The operable control (TERM-167) is any control.", "TERM-167")),
 ("kdry", K, "air driers", "Results, 6", "Whilst automated air driers were considered the most accessible option for most people, the design of the air driers was important.", "V", "air driers", V("Paper towels or a dryer placed and made so that a person can dry both hands from a wheelchair.", "bathroom", "The sound level of a hand dryer (TERM-278) is its noise.", "TERM-278")),
 ("kover", K, "emergency override", "Results, 5", "What you don’t find either is an emergency override for the door.", "V", "emergency override", V("A way to open a toilet door from inside when its lock or motor has failed.", "bathroom", "The door that unlocks from outside (TERM-192) lets a helper in; the sign that a door is released (TERM-193) tells that it can be opened.", "TERM-192", "TERM-193", "TERM-294")),
 ("kmain", K, "ongoing maintenance and regular cleaning", "Abstract", "The ongoing maintenance and regular cleaning of bathrooms, something not captured in regulatory standards,", "V", "maintenance and regular cleaning", V("Whether a toilet room built for disabled people is kept clean, whole and working.", "bathroom", "The durable materials (TERM-236) make it easier; the large toilet room kept free of storage (TERM-308) is about clutter.", "TERM-236", "TERM-308")),
 ("kvar", K, "wheelchair-accessible public bathrooms with varied designs", "Implications", "highlights the value of greater numbers of wheelchair-accessible public bathrooms with varied designs.", "V", "bathrooms with varied designs", V("Several accessible toilets that are not all laid out alike, because no one layout serves everyone.", "bathroom", "Toileting provision planning (TERM-072) is about how many; this is about their being different. The accessible bathroom (TERM-009) is one room.", "TERM-072", "TERM-009")),
 ("kback", K, "rigid backrest behind the toilet seat", "Results, 4", "Accessible toilet design includes a rigid backrest behind the toilet seat", "EX", "TERM-293", S1),
 ("kgrab", K, "Grabrails or handrails installed around an accessible toilet", "Results, 1", "Grabrails or handrails installed around an accessible toilet are not always useful to all wheelchair users.", "EX", "TERM-008", NW),
 ("klever", K, "lever taps", "Results, 6", "Most participants agreed that the lever taps were the best option for them.", "EX", "TERM-191", S1),
 ("kauto", K, "Automated taps", "Results, 6", "Automated taps were described as frustrating because they required multiple presses and didn’t stay on long enough.", "EX", "TERM-241", BR),
 ("kdoor", K, "automated bathroom doors", "Results, 5", "The automated bathroom doors typical in Australian accessible bathrooms were considered easy to use", "EX", "TERM-130", S1),
 ("klock", K, "door is locked", "Results, 5", "I like to know the door is locked properly", "EX", "TERM-294", NW),
 ("ksink", K, "standard heights for sinks", "Results, 6", "For some wheelchair users, the standard heights for sinks remain too high,", "EX", "TERM-365", S1),
]
T = [t for t in T if t[0] not in ("lgrad", "lclw")]
KIND = {t[0]: "length" for t in T if t[5] == "P"}
QQ = {"guard": "Tendrán una altura mínima de 90 cm, cuando la diferencia de cota que protejan sea menor de 6,00 m, y de 1,10 m en los demás casos.", "reinf": "A minimum of 12 mm thick structural grade plywood, or similar."}
QQ["reinf"] = "150 mm 800 to 810 mm 800 to 810 mm"
if __name__ == "__main__":
    r = Run("term_ids")
    for key, ref, ph, sec, q, out, tgt, *ex in T:
        ex = ex[0] if ex else None
        if key + ".obs" in r.d and (key + ".alias" in r.d or key + ".decl" in r.d or key + ".par" in r.d or (out == "NO" and key + ".adj" in r.d)): continue
        try: q = raw(ref, q); w = where(ref, q)
        except LookupError as x: print(x); continue
        if n(ph) not in n(q): print("PHRASE", key); continue
        o = r(key + ".obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", "ES" if ref == E else "EN", "--locator", sec + ", " + w, "--context-quote", q)
        if not o: continue
        oid = o.get("observation_id") or o.get("id"); att = "other_source" if ref == K else "instrument"
        if out == "NO": r(key + ".adj", "adjudicate-term", "--observation-id", oid, "--outcome", "NOT-OURS", "--rationale", tgt); continue
        if out == "EX":
            if r(key + ".adj", "adjudicate-term", "--observation-id", oid, "--outcome", "NAMES-EXISTING", "--term-id", tgt, "--rationale", f"The source uses the phrase for the concept held as {tgt}" + ("." if ex == S1 else f"; the phrase is {ex.lower()} in sense than the term.")):
                r(key + ".alias", "add-alias", "--term-id", tgt, "--observation-id", oid, "--alias-type", ex, "--attestation", att)
            continue
        t = r(key + ".term", "add-term", "--from-observation", oid, "--canonical-en", tgt, "--rationale", ex["why"], "--definition", ex["definition"], "--domain", ex["domain"], "--attestation", att, *[y for d in ex["distinct"] for y in ("--distinct-from", d)])
        if t and out == "V": r(key + ".decl", "decline-parameter", "--term-id", t["term_id"], "--reason", ex["decline"])
        if t and out == "P": r(key + ".par", "add-parameter", "--term-id", t["term_id"], "--quantity-kind", KIND[key], "--quantity-kind-quote", QQ.get(key, q), "--quantity-kind-source-url", URL[ref], "--quantity-kind-source-clause", sec, "--quantity-kind-ref-id", ref)
    r.end()
