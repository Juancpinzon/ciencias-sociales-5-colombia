import streamlit as st
import json

# =====================================================
# CONFIGURACIÓN DE LA PÁGINA
# =====================================================
st.set_page_config(
    page_title="Ciencias Sociales 5º - Colombia",
    page_icon="🇨🇴",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# DATOS DEL CURSO (JSON EMBEBIDO)
# =====================================================
DATA = {
  "curso": "Ciencias Sociales 5º - Colombia",
  "grado": "Quinto de Primaria",
  "pais": "Colombia",
  "unidades": [
    {
      "id": 1,
      "titulo": "Geografía de Colombia: Nuestro Territorio",
      "descripcion": "Exploraremos las maravillas geográficas de nuestro país",
      "temas": [
        {
          "id": 1,
          "titulo": "Las Regiones Naturales de Colombia",
          "contenido_educativo": "Colombia tiene seis regiones naturales maravillosas: Andina, Caribe, Pacífica, Orinoquía, Amazonía e Insular. Cada una tiene paisajes, climas y culturas únicas. La región Andina atraviesa el país con sus montañas, la Caribe nos regala playas hermosas, la Pacífica tiene selvas lluviosas, la Orinoquía extensas llanuras, la Amazonía la selva más grande del mundo, y la Insular nuestras islas paradisiacas.",
          "quiz": [
            {
              "pregunta": "¿Cuántas regiones naturales tiene Colombia?",
              "opciones": ["Cuatro", "Cinco", "Seis", "Siete"],
              "respuesta_correcta": 2,
              "retroalimentacion": "Colombia tiene seis regiones naturales: Andina, Caribe, Pacífica, Orinoquía, Amazonía e Insular."
            },
            {
              "pregunta": "¿Qué región de Colombia está caracterizada por sus extensas llanuras y ganadería?",
              "opciones": ["Región Andina", "Región Orinoquía", "Región Caribe", "Región Pacífica"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La Orinoquía o región de los Llanos Orientales se caracteriza por sus extensas sabanas y actividad ganadera."
            },
            {
              "pregunta": "¿Cuál región colombiana tiene las tres cordilleras?",
              "opciones": ["Región Caribe", "Región Andina", "Región Pacífica", "Región Insular"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La región Andina está atravesada por las cordilleras Oriental, Central y Occidental de los Andes."
            },
            {
              "pregunta": "¿Qué región de Colombia alberga la selva tropical más grande del mundo?",
              "opciones": ["Región Pacífica", "Región Orinoquía", "Región Amazonía", "Región Andina"],
              "respuesta_correcta": 2,
              "retroalimentacion": "La región Amazonía forma parte de la selva amazónica, la más extensa del planeta."
            },
            {
              "pregunta": "¿Cuál región incluye el archipiélago de San Andrés y Providencia?",
              "opciones": ["Región Caribe", "Región Insular", "Región Pacífica", "Región Andina"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La región Insular comprende las islas de San Andrés, Providencia, Santa Catalina y otras islas en el Caribe y el Pacífico."
            }
          ]
        },
        {
          "id": 2,
          "titulo": "El Relieve Colombiano",
          "contenido_educativo": "El relieve de Colombia es muy variado. Tenemos tres cordilleras principales: Oriental, Central y Occidental, que forman parte de los Andes. También encontramos sierras como la Sierra Nevada de Santa Marta, la montaña costera más alta del mundo. Además tenemos valles fértiles entre las montañas, extensas llanuras en los Llanos Orientales y la Amazonía, y costas en dos océanos.",
          "quiz": [
            {
              "pregunta": "¿Cuántas cordilleras atraviesan a Colombia?",
              "opciones": ["Dos", "Tres", "Cuatro", "Cinco"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Colombia está atravesada por tres ramales de la cordillera de los Andes: Oriental, Central y Occidental."
            },
            {
              "pregunta": "¿Cuál es el pico más alto de Colombia?",
              "opciones": ["Nevado del Ruiz", "Pico Cristóbal Colón", "Nevado del Tolima", "Páramo de Sumapaz"],
              "respuesta_correcta": 1,
              "retroalimentacion": "El Pico Cristóbal Colón en la Sierra Nevada de Santa Marta es el punto más alto de Colombia con 5,775 metros."
            },
            {
              "pregunta": "¿Entre qué cordilleras se encuentra el Valle del Cauca?",
              "opciones": ["Oriental y Central", "Central y Occidental", "Oriental y Occidental", "No está entre cordilleras"],
              "respuesta_correcta": 1,
              "retroalimentacion": "El fértil Valle del Cauca se encuentra entre las cordilleras Central y Occidental."
            },
            {
              "pregunta": "¿Qué característica especial tiene la Sierra Nevada de Santa Marta?",
              "opciones": ["Es la más larga", "Es la montaña costera más alta del mundo", "Tiene volcanes activos", "Está en la frontera"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La Sierra Nevada de Santa Marta es la montaña costera más alta del mundo, elevándose desde el mar Caribe."
            },
            {
              "pregunta": "¿Qué tipo de relieve predomina en la Orinoquía?",
              "opciones": ["Montañas", "Llanuras", "Valles", "Mesetas"],
              "respuesta_correcta": 1,
              "retroalimentacion": "En la Orinoquía predominan las llanuras o sabanas, tierras planas ideales para la ganadería."
            }
          ]
        },
        {
          "id": 3,
          "titulo": "Hidrografía: Ríos y Mares de Colombia",
          "contenido_educativo": "Colombia es privilegiada con dos océanos: el Pacífico y el Atlántico (mar Caribe). Nuestro río más importante es el Magdalena, que atraviesa el país. También tenemos el Cauca, el Atrato, el Meta, el Guaviare y muchos ríos amazónicos. Estos ríos son fuentes de vida, transporte, pesca y energía. Colombia tiene cinco vertientes hidrográficas que llevan agua hacia diferentes destinos.",
          "quiz": [
            {
              "pregunta": "¿Cuál es el río más importante de Colombia?",
              "opciones": ["Río Cauca", "Río Amazonas", "Río Magdalena", "Río Meta"],
              "respuesta_correcta": 2,
              "retroalimentacion": "El río Magdalena es el más importante de Colombia, atraviesa el país de sur a norte y fue históricamente la principal vía de comunicación."
            },
            {
              "pregunta": "¿Con cuántos océanos tiene costa Colombia?",
              "opciones": ["Uno", "Dos", "Tres", "Ninguno"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Colombia tiene costas en dos océanos: el océano Pacífico y el océano Atlántico (mar Caribe)."
            },
            {
              "pregunta": "¿Qué río es el principal afluente del río Magdalena?",
              "opciones": ["Río Atrato", "Río Cauca", "Río Meta", "Río Guaviare"],
              "respuesta_correcta": 1,
              "retroalimentacion": "El río Cauca es el principal afluente del Magdalena, uniéndose a él en el departamento de Bolívar."
            },
            {
              "pregunta": "¿Cuántas vertientes hidrográficas tiene Colombia?",
              "opciones": ["Tres", "Cuatro", "Cinco", "Seis"],
              "respuesta_correcta": 2,
              "retroalimentacion": "Colombia tiene cinco vertientes: Caribe, Pacífico, Orinoco, Amazonas y Catatumbo."
            },
            {
              "pregunta": "¿Cuál río colombiano desemboca en el océano Pacífico?",
              "opciones": ["Río Magdalena", "Río Atrato", "Río Meta", "Río Guaviare"],
              "respuesta_correcta": 1,
              "retroalimentacion": "El río Atrato es uno de los principales ríos que desemboca en el océano Pacífico, en el golfo de Urabá."
            }
          ]
        }
      ]
    },
    {
      "id": 2,
      "titulo": "Historia de Colombia: Independencia y República",
      "descripcion": "Descubriremos cómo Colombia se convirtió en un país libre e independiente",
      "temas": [
        {
          "id": 4,
          "titulo": "El Grito de Independencia",
          "contenido_educativo": "El 20 de julio de 1810 los criollos de Santafé protestaron contra el español José González Llorente, quien se negó a prestar un florero. Este incidente desencadenó una revuelta que terminó con la formación de la primera Junta de Gobierno. Aunque no fue una independencia total inmediata, este día marcó el inicio del proceso independentista. Hoy celebramos esta fecha como nuestra fiesta patria.",
          "quiz": [
            {
              "pregunta": "¿En qué fecha se celebra el Grito de Independencia de Colombia?",
              "opciones": ["7 de agosto", "20 de julio", "12 de octubre", "5 de mayo"],
              "respuesta_correcta": 1,
              "retroalimentacion": "El 20 de julio de 1810 se dio el Grito de Independencia en Santafé de Bogotá."
            },
            {
              "pregunta": "¿Qué objeto dio origen al incidente del 20 de julio de 1810?",
              "opciones": ["Una bandera", "Un florero", "Una espada", "Un libro"],
              "respuesta_correcta": 1,
              "retroalimentacion": "El pretexto fue pedir prestado un florero al comerciante español José González Llorente, quien se negó."
            },
            {
              "pregunta": "¿Quién era José González Llorente?",
              "opciones": ["Un patriota criollo", "Un comerciante español", "Un virrey", "Un militar"],
              "respuesta_correcta": 1,
              "retroalimentacion": "José González Llorente era un comerciante español cuya negativa a prestar un florero desencadenó los eventos del 20 de julio."
            },
            {
              "pregunta": "¿Qué se formó el 20 de julio de 1810?",
              "opciones": ["El ejército libertador", "La primera Junta de Gobierno", "La República", "La Constitución"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Se formó la primera Junta de Gobierno, que asumió el poder en lugar de las autoridades españolas."
            },
            {
              "pregunta": "¿Qué ciudad se llamaba Santafé en 1810?",
              "opciones": ["Medellín", "Cartagena", "Bogotá", "Cali"],
              "respuesta_correcta": 2,
              "retroalimentacion": "Santafé de Bogotá era el nombre colonial de nuestra actual capital, Bogotá."
            }
          ]
        },
        {
          "id": 5,
          "titulo": "Simón Bolívar y la Campaña Libertadora",
          "contenido_educativo": "Simón Bolívar, llamado El Libertador, fue el héroe más importante de nuestra independencia. Lideró la Campaña Libertadora que liberó a Colombia del dominio español. En 1819, atravesó los Andes con su ejército y venció a los españoles en la Batalla del Puente de Boyacá el 7 de agosto. Bolívar también libertó Venezuela, Ecuador, Perú y Bolivia. Su sueño era unir a toda Sudamérica.",
          "quiz": [
            {
              "pregunta": "¿Cómo se le conoce a Simón Bolívar?",
              "opciones": ["El Padre de la Patria", "El Libertador", "El Precursor", "El General"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Simón Bolívar es conocido como El Libertador por liberar cinco naciones sudamericanas del dominio español."
            },
            {
              "pregunta": "¿En qué fecha se libró la Batalla del Puente de Boyacá?",
              "opciones": ["20 de julio de 1810", "7 de agosto de 1819", "12 de octubre de 1492", "25 de diciembre de 1820"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La Batalla de Boyacá se libró el 7 de agosto de 1819 y selló la independencia de Colombia."
            },
            {
              "pregunta": "¿Cuántos países libertó Simón Bolívar?",
              "opciones": ["Tres", "Cuatro", "Cinco", "Seis"],
              "respuesta_correcta": 2,
              "retroalimentacion": "Bolívar libertó cinco países: Venezuela, Colombia, Ecuador, Perú y Bolivia (que lleva su nombre)."
            },
            {
              "pregunta": "¿Qué obstáculo natural atravesó Bolívar con su ejército en la Campaña Libertadora?",
              "opciones": ["El río Magdalena", "La cordillera de los Andes", "El desierto", "La selva amazónica"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Bolívar cruzó la cordillera de los Andes en condiciones extremas para sorprender al ejército español."
            },
            {
              "pregunta": "¿Cuál era el gran sueño de Simón Bolívar?",
              "opciones": ["Ser rey de América", "Unir a toda Sudamérica", "Conquistar España", "Fundar una ciudad"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Bolívar soñaba con unir a todos los países sudamericanos en una gran nación llamada la Gran Colombia."
            }
          ]
        },
        {
          "id": 6,
          "titulo": "La Formación de la República",
          "contenido_educativo": "Después de la independencia, Colombia pasó por varios nombres y cambios. Primero fue parte de la Gran Colombia (1819-1830) junto con Venezuela, Ecuador y Panamá. Luego se llamó Nueva Granada, después Confederación Granadina, luego Estados Unidos de Colombia y finalmente República de Colombia desde 1886. En 1903, Panamá se separó. Nuestra historia republicana ha tenido períodos de conflicto pero también de progreso y construcción.",
          "quiz": [
            {
              "pregunta": "¿Qué países formaban la Gran Colombia?",
              "opciones": ["Solo Colombia", "Colombia y Venezuela", "Colombia, Venezuela, Ecuador y Panamá", "Toda Sudamérica"],
              "respuesta_correcta": 2,
              "retroalimentacion": "La Gran Colombia unía los actuales territorios de Colombia, Venezuela, Ecuador y Panamá."
            },
            {
              "pregunta": "¿En qué año se disolvió la Gran Colombia?",
              "opciones": ["1819", "1830", "1886", "1903"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La Gran Colombia se disolvió en 1830 cuando Venezuela y Ecuador se separaron."
            },
            {
              "pregunta": "¿Desde qué año Colombia se llama oficialmente República de Colombia?",
              "opciones": ["1810", "1819", "1886", "1991"],
              "respuesta_correcta": 2,
              "retroalimentacion": "Desde 1886 con la Constitución de ese año, el país se llama oficialmente República de Colombia."
            },
            {
              "pregunta": "¿En qué año Panamá se separó de Colombia?",
              "opciones": ["1830", "1886", "1903", "1991"],
              "respuesta_correcta": 2,
              "retroalimentacion": "Panamá se separó de Colombia en 1903, con apoyo de Estados Unidos para construir el canal."
            },
            {
              "pregunta": "¿Quién fue el primer presidente de la Gran Colombia?",
              "opciones": ["Antonio Nariño", "Simón Bolívar", "Francisco de Paula Santander", "Rafael Núñez"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Simón Bolívar fue el primer presidente de la Gran Colombia, liderando la nación recién independizada."
            }
          ]
        }
      ]
    },
    {
      "id": 3,
      "titulo": "Organización Política de Colombia",
      "descripcion": "Aprenderemos cómo está organizado nuestro país y cómo funciona la democracia",
      "temas": [
        {
          "id": 7,
          "titulo": "La Constitución Política de 1991",
          "contenido_educativo": "La Constitución es la ley más importante de Colombia. Fue creada en 1991 para renovar nuestro país. Define a Colombia como un Estado Social de Derecho, democrático, participativo y pluralista. Garantiza derechos fundamentales como la vida, la educación, la salud y la libertad. También establece los deberes de los ciudadanos y organiza cómo funciona el gobierno. La Constitución nos protege a todos por igual.",
          "quiz": [
            {
              "pregunta": "¿En qué año se promulgó la actual Constitución de Colombia?",
              "opciones": ["1886", "1991", "2000", "2010"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La actual Constitución Política de Colombia fue promulgada el 4 de julio de 1991."
            },
            {
              "pregunta": "¿Qué es la Constitución Política?",
              "opciones": ["Un libro de historia", "La ley más importante del país", "Un acuerdo comercial", "Un tratado de paz"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La Constitución es la ley suprema que organiza el Estado y garantiza los derechos de todos los colombianos."
            },
            {
              "pregunta": "¿Cómo define la Constitución de 1991 a Colombia?",
              "opciones": ["Como monarquía", "Como Estado Social de Derecho", "Como imperio", "Como colonia"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La Constitución define a Colombia como un Estado Social de Derecho, democrático, participativo y pluralista."
            },
            {
              "pregunta": "¿Cuál de estos es un derecho fundamental garantizado por la Constitución?",
              "opciones": ["Tener mascota", "La vida", "Viajar al extranjero", "Tener carro"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La vida es un derecho fundamental, junto con la educación, la salud, la igualdad y la libertad."
            },
            {
              "pregunta": "¿Qué establece la Constitución además de los derechos?",
              "opciones": ["Solo derechos", "Derechos y deberes", "Solo deberes", "Ni derechos ni deberes"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La Constitución establece tanto derechos como deberes de los ciudadanos colombianos."
            }
          ]
        },
        {
          "id": 8,
          "titulo": "Las Ramas del Poder Público",
          "contenido_educativo": "En Colombia el poder público está dividido en tres ramas independientes para evitar abusos. La Rama Ejecutiva la lidera el Presidente y se encarga de gobernar y administrar el país. La Rama Legislativa es el Congreso (Senado y Cámara de Representantes) que crea las leyes. La Rama Judicial son los jueces y tribunales que imparten justicia. Además existen organismos de control como la Procuraduría y la Contraloría.",
          "quiz": [
            {
              "pregunta": "¿Cuántas ramas del poder público tiene Colombia?",
              "opciones": ["Dos", "Tres", "Cuatro", "Cinco"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Colombia tiene tres ramas del poder público: Ejecutiva, Legislativa y Judicial."
            },
            {
              "pregunta": "¿Quién lidera la Rama Ejecutiva?",
              "opciones": ["Los jueces", "El Presidente de la República", "El Congreso", "El Procurador"],
              "respuesta_correcta": 1,
              "retroalimentacion": "El Presidente de la República es el jefe de la Rama Ejecutiva y del Estado colombiano."
            },
            {
              "pregunta": "¿Qué función tiene la Rama Legislativa?",
              "opciones": ["Gobernar", "Crear leyes", "Juzgar delitos", "Controlar el gobierno"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La Rama Legislativa, formada por el Congreso, tiene la función de crear, modificar y aprobar las leyes."
            },
            {
              "pregunta": "¿Qué conforman el Congreso de la República?",
              "opciones": ["Solo el Senado", "Solo la Cámara", "El Senado y la Cámara de Representantes", "Los ministerios"],
              "respuesta_correcta": 2,
              "retroalimentacion": "El Congreso está conformado por dos cámaras: el Senado y la Cámara de Representantes."
            },
            {
              "pregunta": "¿Cuál es la función de la Rama Judicial?",
              "opciones": ["Crear leyes", "Gobernar el país", "Impartir justicia", "Cobrar impuestos"],
              "respuesta_correcta": 2,
              "retroalimentacion": "La Rama Judicial, conformada por jueces y tribunales, se encarga de impartir justicia y resolver conflictos."
            }
          ]
        },
        {
          "id": 9,
          "titulo": "Derechos y Deberes de los Ciudadanos",
          "contenido_educativo": "Como colombianos tenemos derechos fundamentales que nadie puede quitarnos: vida, educación, salud, vivienda, igualdad y libertad. También tenemos derechos políticos como elegir y ser elegidos. Pero con los derechos vienen deberes: respetar las leyes, cuidar el medio ambiente, pagar impuestos cuando seamos adultos, defender la patria y colaborar con la justicia. Los niños tienen derechos especiales y el Estado debe protegerlos siempre.",
          "quiz": [
            {
              "pregunta": "¿Cuál de estos es un derecho fundamental de todos los colombianos?",
              "opciones": ["Tener celular", "La educación", "Tener carro", "Viajar"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La educación es un derecho fundamental garantizado por la Constitución para todos los colombianos."
            },
            {
              "pregunta": "¿Cuál es un deber de los ciudadanos colombianos?",
              "opciones": ["Ver televisión", "Respetar las leyes", "Tener mascota", "Jugar fútbol"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Respetar y cumplir las leyes es uno de los deberes principales de todos los ciudadanos."
            },
            {
              "pregunta": "¿A partir de qué edad pueden votar los colombianos?",
              "opciones": ["16 años", "18 años", "21 años", "25 años"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Los ciudadanos colombianos pueden ejercer su derecho al voto a partir de los 18 años."
            },
            {
              "pregunta": "¿Cuál de estos es un deber ambiental de los ciudadanos?",
              "opciones": ["Contaminar ríos", "Cuidar el medio ambiente", "Talar árboles", "Botar basura"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Todos los colombianos tenemos el deber de proteger y cuidar el medio ambiente y los recursos naturales."
            },
            {
              "pregunta": "Según la Constitución, ¿quién merece protección especial?",
              "opciones": ["Los adultos", "Los niños", "Los ancianos", "Todas las anteriores"],
              "respuesta_correcta": 3,
              "retroalimentacion": "La Constitución otorga protección especial a niños, ancianos y personas en condición de vulnerabilidad."
            }
          ]
        }
      ]
    },
    {
      "id": 4,
      "titulo": "Organización Territorial y Diversidad Cultural",
      "descripcion": "Conoceremos cómo está dividido nuestro país y su riqueza cultural",
      "temas": [
        {
          "id": 10,
          "titulo": "Departamentos y Municipios de Colombia",
          "contenido_educativo": "Colombia está organizada en 32 departamentos y un Distrito Capital (Bogotá). Cada departamento tiene su capital y está dividido en municipios. Los departamentos más grandes son Amazonas, Vichada y Caquetá. Los más poblados son Bogotá, Antioquia y Valle del Cauca. Cada departamento tiene un gobernador elegido por voto popular. Los municipios son gobernados por alcaldes. Esta organización permite que cada región administre mejor sus recursos.",
          "quiz": [
            {
              "pregunta": "¿Cuántos departamentos tiene Colombia?",
              "opciones": ["28", "30", "32", "35"],
              "respuesta_correcta": 2,
              "retroalimentacion": "Colombia tiene 32 departamentos más el Distrito Capital de Bogotá."
            },
            {
              "pregunta": "¿Cuál es la capital de Colombia?",
              "opciones": ["Medellín", "Cali", "Bogotá", "Cartagena"],
              "respuesta_correcta": 2,
              "retroalimentacion": "Bogotá es la capital de Colombia y es un Distrito Capital con régimen especial."
            },
            {
              "pregunta": "¿Quién gobierna un departamento?",
              "opciones": ["Un alcalde", "Un gobernador", "Un presidente", "Un senador"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Cada departamento es gobernado por un gobernador elegido por votación popular."
            },
            {
              "pregunta": "¿Cuál es la capital del departamento de Antioquia?",
              "opciones": ["Cali", "Medellín", "Barranquilla", "Cartagena"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Medellín es la capital del departamento de Antioquia y la segunda ciudad más poblada de Colombia."
            },
            {
              "pregunta": "¿Cómo se llama la persona que gobierna un municipio?",
              "opciones": ["Gobernador", "Alcalde", "Presidente", "Concejal"],
              "respuesta_correcta": 1,
              "retroalimentacion": "El alcalde es la autoridad que gobierna un municipio, elegido popularmente cada cuatro años."
            }
          ]
        },
        {
          "id": 11,
          "titulo": "Diversidad Cultural y Étnica",
          "contenido_educativo": "Colombia es un país multicultural y pluriétnico. Tenemos población mestiza (la mayoría), afrodescendiente, indígena y blanca. Existen más de 80 pueblos indígenas con sus propias lenguas y tradiciones. Las comunidades afrocolombianas, especialmente en el Pacífico y el Caribe, enriquecen nuestra música y cultura. Esta diversidad es nuestra mayor riqueza. La Constitución protege todas las culturas y promueve el respeto a la diferencia.",
          "quiz": [
            {
              "pregunta": "¿Qué significa que Colombia sea un país pluriétnico?",
              "opciones": ["Que tiene un solo idioma", "Que tiene varias etnias o grupos culturales", "Que tiene muchas ciudades", "Que es muy grande"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Pluriétnico significa que Colombia tiene varias etnias: mestizos, afrodescendientes, indígenas y otros grupos."
            },
            {
              "pregunta": "¿Aproximadamente cuántos pueblos indígenas hay en Colombia?",
              "opciones": ["10", "40", "Más de 80", "200"],
              "respuesta_correcta": 2,
              "retroalimentacion": "Colombia tiene más de 80 pueblos indígenas, cada uno con su lengua, cultura y tradiciones propias."
            },
            {
              "pregunta": "¿En qué regiones hay mayor presencia de comunidades afrocolombianas?",
              "opciones": ["Andina y Orinoquía", "Pacífico y Caribe", "Amazonía y Andina", "Solo en Bogotá"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Las comunidades afrocolombianas están principalmente en las regiones Pacífico y Caribe, aunque están en todo el país."
            },
            {
              "pregunta": "¿Qué protege la Constitución de 1991 respecto a las culturas?",
              "opciones": ["Solo la cultura española", "Todas las culturas y la diversidad", "Solo la cultura mestiza", "Ninguna cultura"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La Constitución reconoce y protege la diversidad étnica y cultural como una riqueza de la nación."
            },
            {
              "pregunta": "¿Cuál es el grupo poblacional mayoritario en Colombia?",
              "opciones": ["Indígenas", "Afrodescendientes", "Mestizos", "Blancos"],
              "respuesta_correcta": 2,
              "retroalimentacion": "La mayoría de la población colombiana es mestiza, resultado de la mezcla de diferentes etnias."
            }
          ]
        },
        {
          "id": 12,
          "titulo": "Símbolos Patrios de Colombia",
          "contenido_educativo": "Los símbolos patrios representan nuestra identidad como nación. La Bandera tiene tres colores: amarillo (riquezas), azul (mares) y rojo (sangre de los héroes). El Escudo muestra nuestra geografía, fauna y libertad con el cóndor. El Himno Nacional fue compuesto por Rafael Núñez con música de Oreste Sindici, cantando al orgullo de ser colombianos. También tenemos símbolos naturales: la palma de cera, la orquídea Cattleya y el cóndor.",
          "quiz": [
            {
              "pregunta": "¿Cuántos colores tiene la bandera de Colombia?",
              "opciones": ["Dos", "Tres", "Cuatro", "Cinco"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La bandera de Colombia tiene tres colores: amarillo, azul y rojo."
            },
            {
              "pregunta": "¿Qué representa el color amarillo de la bandera?",
              "opciones": ["El mar", "Las riquezas del país", "La sangre", "Los bosques"],
              "respuesta_correcta": 1,
              "retroalimentacion": "El amarillo representa las riquezas naturales y el oro de Colombia."
            },
            {
              "pregunta": "¿Quién escribió la letra del Himno Nacional?",
              "opciones": ["Simón Bolívar", "Rafael Núñez", "Gabriel García Márquez", "Oreste Sindici"],
              "respuesta_correcta": 1,
              "retroalimentacion": "Rafael Núñez, quien fue presidente de Colombia, escribió la letra del Himno Nacional."
            },
            {
              "pregunta": "¿Cuál es el ave nacional de Colombia?",
              "opciones": ["El águila", "El tucán", "El cóndor", "El colibrí"],
              "respuesta_correcta": 2,
              "retroalimentacion": "El cóndor de los Andes es el ave nacional de Colombia y aparece en nuestro escudo."
            },
            {
              "pregunta": "¿Cuál es el árbol nacional de Colombia?",
              "opciones": ["El pino", "La palma de cera", "El roble", "El ceibo"],
              "respuesta_correcta": 1,
              "retroalimentacion": "La palma de cera del Quindío es el árbol nacional de Colombia, la palma más alta del mundo."
            }
          ]
        }
      ]
    }
  ],
  "metadata": {
    "version": "1.0",
    "fecha_creacion": "2025",
    "alineacion_curricular": "DBA Ciencias Sociales Grado 5º - MEN Colombia",
    "total_unidades": 4,
    "total_temas": 12,
    "total_preguntas": 60,
    "nivel_educativo": "Básica Primaria",
    "edad_objetivo": "10-11 años"
  }
}

# =====================================================
# ESTILOS CSS PERSONALIZADOS
# =====================================================
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #FCD116 33.33%, #003893 33.33%, #003893 66.66%, #CE1126 66.66%);
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        color: white;
        margin-bottom: 20px;
    }
    .tema-card {
        background-color: #f0f8ff;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #003893;
        margin: 10px 0;
    }
    .stButton>button {
        background-color: #003893;
        color: white;
        border-radius: 10px;
        padding: 10px 30px;
        font-size: 16px;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #CE1126;
    }
</style>
""", unsafe_allow_html=True)

# =====================================================
# INICIALIZACIÓN DE SESSION STATE
# =====================================================
if 'respuestas_usuario' not in st.session_state:
    st.session_state.respuestas_usuario = {}
if 'quiz_verificado' not in st.session_state:
    st.session_state.quiz_verificado = False
if 'puntuacion' not in st.session_state:
    st.session_state.puntuacion = 0

# =====================================================
# ENCABEZADO PRINCIPAL
# =====================================================
st.markdown('<div class="main-header"><h1>🇨🇴 Ciencias Sociales 5º - Colombia 🇨🇴</h1></div>', unsafe_allow_html=True)

# =====================================================
# BARRA LATERAL - NAVEGACIÓN
# =====================================================
st.sidebar.title("📚 Navegación del Curso")
st.sidebar.markdown("---")

# Selector de Unidad
nombres_unidades = [f"Unidad {u['id']}: {u['titulo']}" for u in DATA['unidades']]
unidad_seleccionada_idx = st.sidebar.selectbox(
    "🎯 Selecciona una Unidad:",
    range(len(DATA['unidades'])),
    format_func=lambda x: nombres_unidades[x]
)

unidad_actual = DATA['unidades'][unidad_seleccionada_idx]

# Mostrar descripción de la unidad
st.sidebar.info(f"📖 {unidad_actual['descripcion']}")

# Selector de Tema
nombres_temas = [f"{t['titulo']}" for t in unidad_actual['temas']]
tema_seleccionado_idx = st.sidebar.selectbox(
    "📝 Selecciona un Tema:",
    range(len(unidad_actual['temas'])),
    format_func=lambda x: nombres_temas[x]
)

tema_actual = unidad_actual['temas'][tema_seleccionado_idx]

# Información adicional en sidebar
st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 Información del Curso")
st.sidebar.write(f"**Grado:** {DATA['grado']}")
st.sidebar.write(f"**Total de Unidades:** {DATA['metadata']['total_unidades']}")
st.sidebar.write(f"**Total de Temas:** {DATA['metadata']['total_temas']}")
st.sidebar.write(f"**Total de Preguntas:** {DATA['metadata']['total_preguntas']}")

# =====================================================
# ÁREA PRINCIPAL - CONTENIDO DEL TEMA
# =====================================================
st.title(f"📖 {tema_actual['titulo']}")

# Mostrar el contenido educativo
st.markdown('<div class="tema-card">', unsafe_allow_html=True)
st.info(f"**📚 Aprende sobre este tema:**\n\n{tema_actual['contenido_educativo']}")
st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")

# =====================================================
# SECCIÓN DE QUIZ
# =====================================================
st.header("🎯 ¡Pon a prueba tus conocimientos!")
st.markdown("**Responde las siguientes preguntas:**")

# Resetear el estado cuando se cambia de tema
tema_key = f"unidad_{unidad_actual['id']}_tema_{tema_actual['id']}"
if 'tema_actual_key' not in st.session_state or st.session_state.tema_actual_key != tema_key:
    st.session_state.tema_actual_key = tema_key
    st.session_state.respuestas_usuario = {}
    st.session_state.quiz_verificado = False
    st.session_state.puntuacion = 0

# Mostrar las preguntas del quiz
quiz = tema_actual['quiz']
for idx, pregunta_data in enumerate(quiz):
    st.markdown(f"### Pregunta {idx + 1}")
    
    # Radio button para las opciones
    respuesta = st.radio(
        pregunta_data['pregunta'],
        pregunta_data['opciones'],
        key=f"pregunta_{idx}",
        index=None if not st.session_state.quiz_verificado else st.session_state.respuestas_usuario.get(idx, None)
    )
    
    # Guardar la respuesta del usuario
    if respuesta:
        st.session_state.respuestas_usuario[idx] = pregunta_data['opciones'].index(respuesta)
    
    # Si ya se verificó, mostrar feedback
    if st.session_state.quiz_verificado and idx in st.session_state.respuestas_usuario:
        respuesta_usuario_idx = st.session_state.respuestas_usuario[idx]
        respuesta_correcta_idx = pregunta_data['respuesta_correcta']
        
        if respuesta_usuario_idx == respuesta_correcta_idx:
            st.success(f"✅ ¡Correcto! {pregunta_data['retroalimentacion']}")
        else:
            st.error(f"❌ Incorrecto. {pregunta_data['retroalimentacion']}")
    
    st.markdown("---")

# =====================================================
# BOTÓN DE VERIFICACIÓN
# =====================================================
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    if not st.session_state.quiz_verificado:
        if st.button("🔍 Verificar Respuestas", use_container_width=True):
            # Verificar que todas las preguntas fueron respondidas
            if len(st.session_state.respuestas_usuario) < len(quiz):
                st.warning("⚠️ Por favor responde todas las preguntas antes de verificar.")
            else:
                # Calcular puntuación
                correctas = 0
                for idx, pregunta_data in enumerate(quiz):
                    if st.session_state.respuestas_usuario.get(idx) == pregunta_data['respuesta_correcta']:
                        correctas += 1
                
                st.session_state.puntuacion = correctas
                st.session_state.quiz_verificado = True
                st.rerun()
    else:
        if st.button("🔄 Reintentar Quiz", use_container_width=True):
            st.session_state.respuestas_usuario = {}
            st.session_state.quiz_verificado = False
            st.session_state.puntuacion = 0
            st.rerun()

# =====================================================
# MOSTRAR PUNTUACIÓN FINAL
# =====================================================
if st.session_state.quiz_verificado:
    total_preguntas = len(quiz)
    puntuacion = st.session_state.puntuacion
    porcentaje = (puntuacion / total_preguntas) * 100
    
    st.markdown("---")
    st.header("📊 Resultados")
    
    # Métricas visuales
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("✅ Correctas", f"{puntuacion}")
    with col2:
        st.metric("❌ Incorrectas", f"{total_preguntas - puntuacion}")
    with col3:
        st.metric("📈 Porcentaje", f"{porcentaje:.1f}%")
    
    # Mensaje motivacional según el desempeño
    if puntuacion == total_preguntas:
        st.success("🎉 ¡EXCELENTE! ¡Obtuviste todas las respuestas correctas! ¡Eres un experto!")
        st.balloons()
    elif porcentaje >= 80:
        st.success("🌟 ¡MUY BIEN! Tienes un gran dominio del tema. ¡Sigue así!")
    elif porcentaje >= 60:
        st.info("👍 ¡BUEN TRABAJO! Vas por buen camino. Revisa el contenido nuevamente para mejorar.")
    else:
        st.warning("💪 ¡NO TE RINDAS! Lee el contenido educativo nuevamente e intenta otra vez. ¡Tú puedes!")

# =====================================================
# FOOTER
# =====================================================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p>🇨🇴 <b>Ciencias Sociales 5º - Colombia</b> 🇨🇴</p>
    <p>Aplicación educativa basada en los DBA del Ministerio de Educación Nacional</p>
    <p><em>Desarrollado con ❤️ para estudiantes colombianos</em></p>
</div>
""", unsafe_allow_html=True)