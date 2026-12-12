"""
Teste de Tipos de Consciência Ambiental
---------------------------------------
Aplicativo em Streamlit (somente em português) que identifica, por meio de um
teste de escolha única, o perfil de consciência ambiental de uma pessoa em
porcentagens que somam 100 %.

Tipos: ECO Ecocêntrica · ANT Antropocêntrica · TEC Tecnocêntrica ·
       ACT Ativa/Proativa · APA Apática/Indiferente

Arquivo único: não precisa de outros .py. Gráficos com Altair (incluído no Streamlit).
Executar:  streamlit run app.py
"""

import datetime
import random

import altair as alt
import pandas as pd
import streamlit as st


# ===========================================================================
# TEXTOS EM PORTUGUÊS
# ===========================================================================
ORDEN = ["ECO", "ANT", "TEC", "ACT", "APA"]


TIPOS_BASE = {
    "ECO": {"emoji": "🌿", "color": "#2E7D32"},
    "ANT": {"emoji": "🏙️", "color": "#1565C0"},
    "TEC": {"emoji": "⚙️", "color": "#6A1B9A"},
    "ACT": {"emoji": "📣", "color": "#E65100"},
    "APA": {"emoji": "😐", "color": "#757575"},
}

# ---------------------------------------------------------------------------
# TIPOS DE CONCIENCIA AMBIENTAL / TIPOS DE CONSCIÊNCIA AMBIENTAL
# ---------------------------------------------------------------------------
TIPOS = {
    "pt": {
        "ECO": {
            "nombre": "Ecocêntrica",
            "descripcion": (
                "Valoriza a natureza por si mesma, independentemente de sua utilidade "
                "para o ser humano. Sente uma conexão emocional e ética com os seres "
                "vivos e os ecossistemas."
            ),
            "caracteristicas": [
                "Respeito por todas as formas de vida.",
                "Sensibilidade emocional diante da perda da natureza e de espécies.",
                "Disposição para abrir mão de confortos ou benefícios econômicos para proteger ecossistemas.",
                "Vê-se como parte da natureza, não como sua dona.",
            ],
            "fortalezas": [
                "Motivação ética forte e estável.",
                "Defesa ativa da biodiversidade.",
                "Tendência ao consumo responsável.",
            ],
            "mejorar": [
                "Pode ficar na sensibilidade sem passar à ação coletiva.",
                "Pode subestimar as necessidades sociais e econômicas das pessoas.",
                "Risco de ecoansiedade diante de más notícias ambientais.",
            ],
            "recomendaciones": [
                "Canalize sua sensibilidade em voluntariado de conservação ou reflorestamento.",
                "Aprenda a dialogar com quem prioriza o desenvolvimento econômico.",
                "Participe de programas de ciência cidadã (monitoramento de aves, flora, água).",
            ],
            "referencia": "Thompson e Barton (1994); Naess (1973), ecologia profunda.",
        },
        "ANT": {
            "nombre": "Antropocêntrica",
            "descripcion": (
                "Protege o meio ambiente principalmente porque dele dependem a saúde, "
                "a economia e a qualidade de vida das pessoas e das futuras gerações."
            ),
            "caracteristicas": [
                "Preocupação centrada na saúde e no bem-estar humano.",
                "Valorização utilitária dos recursos naturais.",
                "Sensibilidade à economia de dinheiro e aos incentivos econômicos.",
                "Interesse pelo bem-estar das futuras gerações.",
            ],
            "fortalezas": [
                "Pragmatismo e senso prático.",
                "Facilidade para relacionar o cuidado ambiental com benefícios concretos.",
                "Abertura ao desenvolvimento sustentável.",
            ],
            "mejorar": [
                "Pode justificar danos ambientais se houver benefício econômico.",
                "Menor valorização de espécies ou ecossistemas «sem utilidade» aparente.",
                "Seu comportamento pró-ambiental costuma depender de incentivos.",
            ],
            "recomendaciones": [
                "Explore o conceito de serviços ecossistêmicos e seu valor real.",
                "Calcule sua pegada ecológica para dimensionar seu impacto.",
                "Reflita sobre o valor das espécies além de sua utilidade.",
            ],
            "referencia": "Thompson e Barton (1994).",
        },
        "TEC": {
            "nombre": "Tecnocêntrica",
            "descripcion": (
                "Confia que a ciência, a tecnologia e uma boa gestão podem resolver os "
                "problemas ambientais sem mudar radicalmente o estilo de vida."
            ),
            "caracteristicas": [
                "Otimismo em relação à inovação tecnológica.",
                "Interesse por energias renováveis, eficiência e tecnologias verdes.",
                "Foco em soluções técnicas e de gestão.",
                "Acredita que crescimento econômico e meio ambiente são compatíveis.",
            ],
            "fortalezas": [
                "Orientação para soluções concretas.",
                "Adota cedo inovações verdes (LED, painéis solares, veículos elétricos).",
                "Visão baseada em dados e evidências.",
            ],
            "mejorar": [
                "Pode delegar toda a responsabilidade à tecnologia.",
                "Risco de «efeito rebote»: economizar com eficiência e depois consumir mais.",
                "Pode subestimar a necessidade de mudar hábitos e os limites do planeta.",
            ],
            "recomendaciones": [
                "Combine a tecnologia com a redução do consumo.",
                "Informe-se sobre o efeito rebote (paradoxo de Jevons).",
                "Participe de projetos de inovação social e ambiental na sua comunidade.",
            ],
            "referencia": "O'Riordan (1981), tecnocentrismo vs. ecocentrismo.",
        },
        "ACT": {
            "nombre": "Ativa / Proativa",
            "descripcion": (
                "Transforma sua preocupação ambiental em ação pessoal e coletiva: "
                "participa, organiza, propõe e exige mudanças."
            ),
            "caracteristicas": [
                "Alta participação cidadã e comunitária.",
                "Liderança e capacidade de mobilizar outras pessoas.",
                "Coerência entre o que pensa e o que faz.",
                "Forte senso de justiça ambiental.",
            ],
            "fortalezas": [
                "Gera impacto real e visível em seu entorno.",
                "Influencia positivamente outras pessoas.",
                "Exerce vigilância cidadã sobre projetos e autoridades.",
            ],
            "mejorar": [
                "Risco de esgotamento ou desgaste pessoal.",
                "Pode gerar polarização se não dialogar.",
                "Precisa sustentar suas propostas com evidências técnicas.",
            ],
            "recomendaciones": [
                "Fundamente suas propostas com dados e fontes confiáveis.",
                "Trabalhe em rede e cuide da sua energia para manter o compromisso.",
                "Forme novas lideranças ambientais na sua comunidade.",
            ],
            "referencia": "Stern (2000); dimensão ativa da consciência ambiental (Chuliá, 1995; Gomera, 2008).",
        },
        "APA": {
            "nombre": "Apática / Indiferente",
            "descripcion": (
                "Demonstra pouco interesse ou pouca percepção de responsabilidade diante "
                "dos problemas ambientais; considera que não a afetam ou que não pode fazer nada."
            ),
            "caracteristicas": [
                "Baixa percepção do risco ambiental.",
                "Delega a responsabilidade a outros (governo, empresas).",
                "Prioriza o conforto e o preço.",
                "Ceticismo em relação aos problemas ambientais.",
            ],
            "fortalezas": [
                "Grande potencial de mudança com informação prática e próxima.",
                "Pequenas mudanças de hábito geram uma melhora notável.",
                "Costuma responder bem a exemplos concretos do seu entorno.",
            ],
            "mejorar": [
                "Desconhecimento dos impactos de seus hábitos diários.",
                "Hábitos de alto consumo de água, energia e plásticos.",
                "Pouca participação em iniciativas ambientais.",
            ],
            "recomendaciones": [
                "Comece com um hábito simples: garrafa reutilizável ou apagar as luzes.",
                "Informe-se sobre os problemas ambientais da sua cidade.",
                "Acompanhe alguém em uma atividade ambiental (limpeza, plantio).",
            ],
            "referencia": "Thompson e Barton (1994), apatia ambiental.",
        },
    },
}

# ---------------------------------------------------------------------------
# PREGUNTAS / PERGUNTAS
# ---------------------------------------------------------------------------
PREGUNTAS = {
    "pt": [
        {"texto": "Por que você acha importante cuidar de uma floresta?", "opciones": {
            "ECO": "Porque as florestas e suas espécies têm valor por si mesmas.",
            "ANT": "Porque nos dão água, ar limpo, madeira e recursos para viver.",
            "TEC": "Porque com boa tecnologia e gestão podemos aproveitá-las sem esgotá-las.",
            "ACT": "Porque, se não a defendermos de forma organizada, ninguém o fará.",
            "APA": "Nunca pensei muito nisso; não me afeta diretamente."}},
        {"texto": "Quando você vê lixo na rua ou na praia, você…", "opciones": {
            "ECO": "Penso no dano que causa aos animais e ao ecossistema.",
            "ANT": "Fico preocupado(a) porque pode afetar a saúde das pessoas.",
            "TEC": "Penso que são necessários melhores sistemas de coleta e reciclagem.",
            "ACT": "Recolho, incentivo outros a fazer o mesmo ou denuncio o problema.",
            "APA": "Sigo meu caminho; é responsabilidade da prefeitura."}},
        {"texto": "Sobre as mudanças climáticas, você pensa que…", "opciones": {
            "ECO": "É uma crise que ameaça todas as formas de vida do planeta.",
            "ANT": "É grave porque coloca em risco a economia e o bem-estar humano.",
            "TEC": "A inovação (energias limpas, captura de carbono) vai resolvê-las.",
            "ACT": "Exigem ação cidadã e pressão sobre governos e empresas já.",
            "APA": "É muito exagerado; há problemas mais importantes."}},
        {"texto": "Ao comprar um produto, o que mais pesa na sua decisão é…", "opciones": {
            "ECO": "Que não prejudique a natureza nem os animais.",
            "ANT": "O preço e que seja bom para a minha saúde.",
            "TEC": "Que seja eficiente ou inovador (economia de energia, tecnologia verde).",
            "ACT": "Apoiar empresas com compromisso ambiental e evitar as que poluem.",
            "APA": "Só o preço e a praticidade."}},
        {"texto": "Sobre a água que você usa em casa…", "opciones": {
            "ECO": "Cuido porque é escassa e dela dependem rios e espécies.",
            "ANT": "Cuido para pagar menos e para que não falte para minha família.",
            "TEC": "Uso dispositivos economizadores (torneiras, vasos sanitários de baixo consumo).",
            "ACT": "Cuido e promovo campanhas de economia na minha comunidade.",
            "APA": "Não presto muita atenção em quanto consumo."}},
        {"texto": "Uma empresa quer se instalar perto de uma área natural. Você pensa que…", "opciones": {
            "ECO": "Sou contra se prejudicar ecossistemas, mesmo que gere empregos.",
            "ANT": "Se gerar empregos e desenvolvimento, cuidando do meio ambiente, tudo bem.",
            "TEC": "É aceitável se usar a melhor tecnologia para reduzir os impactos.",
            "ACT": "Participo de audiências e consultas para fiscalizar o projeto.",
            "APA": "Não me interessa, desde que não me afete."}},
        {"texto": "No seu tempo livre, você prefere…", "opciones": {
            "ECO": "Contemplar a natureza, caminhar ou observar aves.",
            "ANT": "Atividades ao ar livre que me relaxem e melhorem minha saúde.",
            "TEC": "Aprender sobre inovações, aplicativos ou energias renováveis.",
            "ACT": "Fazer voluntariado ambiental: limpezas, reflorestamento.",
            "APA": "Atividades que não têm nada a ver com o meio ambiente."}},
        {"texto": "Sobre a reciclagem…", "opciones": {
            "ECO": "Separo o lixo porque reduz a pressão sobre a natureza.",
            "ANT": "Reciclo quando obtenho algum benefício (dinheiro, pontos, economia).",
            "TEC": "Deveria ser automatizada com usinas modernas de tratamento.",
            "ACT": "Separo o lixo e já motivei vizinhos ou colegas a fazer o mesmo.",
            "APA": "Não separo; não acho que adiante muito."}},
        {"texto": "Sobre os animais ameaçados de extinção…", "opciones": {
            "ECO": "Têm direito de existir, mesmo que não nos tragam nenhum benefício.",
            "ANT": "Importam porque nos fornecem remédios, alimentos ou turismo.",
            "TEC": "A ciência pode salvá-los (bancos genéticos, criação em cativeiro).",
            "ACT": "É preciso apoiar organizações e denunciar a caça e o tráfico.",
            "APA": "É algo natural; as espécies sempre se extinguiram."}},
        {"texto": "Para se locomover, você escolhe…", "opciones": {
            "ECO": "O meio que menos polua, mesmo que demore mais.",
            "ANT": "O mais rápido e confortável; se também for barato e saudável, melhor.",
            "TEC": "Tenho interesse por carros elétricos ou híbridos.",
            "ACT": "Bicicleta, caminhada ou transporte público, e incentivo isso.",
            "APA": "O que for mais cômodo, sem pensar na poluição."}},
        {"texto": "Sobre a energia na sua casa…", "opciones": {
            "ECO": "Reduzo o consumo porque gerar energia afeta os ecossistemas.",
            "ANT": "Economizo luz para pagar menos.",
            "TEC": "Uso lâmpadas LED, aparelhos eficientes ou me interesso por painéis solares.",
            "ACT": "Compartilho dicas de economia e apoio iniciativas de energia limpa.",
            "APA": "Deixo luzes e aparelhos ligados sem me preocupar."}},
        {"texto": "Quem é o principal responsável pelos problemas ambientais?", "opciones": {
            "ECO": "Um modelo de vida em que o ser humano se acha dono da natureza.",
            "ANT": "O governo, que deve garantir a qualidade de vida da população.",
            "TEC": "A falta de ciência e tecnologia aplicadas às soluções.",
            "ACT": "Todos nós; a sociedade organizada deve exigir mudanças.",
            "APA": "Não é problema meu."}},
        {"texto": "Quando você vê notícias ambientais…", "opciones": {
            "ECO": "Fico comovido(a) e triste com as perdas da natureza.",
            "ANT": "Me interessam quando afetam minha saúde ou minha economia.",
            "TEC": "Me interessam as que falam de inovações e soluções.",
            "ACT": "Compartilho e procuro saber como agir.",
            "APA": "Passo direto."}},
        {"texto": "Sobre os plásticos descartáveis…", "opciones": {
            "ECO": "Evito pensando nos mares e na fauna.",
            "ANT": "Evito quando me custam dinheiro (por exemplo, a cobrança de sacolas).",
            "TEC": "Devem ser substituídos por bioplásticos ou novos materiais.",
            "ACT": "Levo minha sacola e garrafa, e defendo que sejam proibidos.",
            "APA": "Uso sem problema; são práticos."}},
        {"texto": "As áreas verdes da sua cidade são importantes porque…", "opciones": {
            "ECO": "São habitat para aves, insetos e plantas.",
            "ANT": "Melhoram a saúde e valorizam os imóveis.",
            "TEC": "Podem ser geridas com irrigação tecnificada e sensores.",
            "ACT": "Participo do seu cuidado ou reclamo quando são abandonadas.",
            "APA": "Tanto faz se há um parque ou um estacionamento."}},
        {"texto": "Se pedirem para você assinar uma petição ambiental…", "opciones": {
            "ECO": "Assino se proteger ecossistemas ou espécies.",
            "ANT": "Assino se beneficiar diretamente a minha comunidade.",
            "TEC": "Assino se propuser soluções técnicas viáveis.",
            "ACT": "Assino, divulgo e participo das ações.",
            "APA": "Não costumo assinar."}},
        {"texto": "Sobre desenvolvimento econômico e meio ambiente, você acredita que…", "opciones": {
            "ECO": "Há limites naturais que a economia não deve ultrapassar.",
            "ANT": "O bem-estar humano é prioridade, usando a natureza de forma sustentável.",
            "TEC": "São compatíveis graças à tecnologia.",
            "ACT": "É necessária uma mudança de modelo impulsionada pela sociedade.",
            "APA": "O desenvolvimento é o que importa; o meio ambiente é secundário."}},
        {"texto": "Na sua alimentação…", "opciones": {
            "ECO": "Prefiro alimentos produzidos com respeito à natureza e aos animais.",
            "ANT": "Escolho o mais saudável para mim e minha família.",
            "TEC": "Tenho interesse por alimentos inovadores (hidroponia, proteínas alternativas).",
            "ACT": "Compro de produtores locais e apoio feiras ou hortas comunitárias.",
            "APA": "Como qualquer coisa, sem pensar no seu impacto."}},
        {"texto": "O que motiva você a cuidar do meio ambiente?", "opciones": {
            "ECO": "O respeito e a conexão com a natureza.",
            "ANT": "Garantir o bem-estar das pessoas e das futuras gerações.",
            "TEC": "A curiosidade por encontrar soluções eficientes.",
            "ACT": "Meu senso de justiça e compromisso social.",
            "APA": "Quase nada me motiva."}},
        {"texto": "Com qual frase você mais se identifica?", "opciones": {
            "ECO": "«Somos parte da natureza, não seus donos».",
            "ANT": "«Cuidar do planeta é cuidar de nós mesmos».",
            "TEC": "«A ciência e a tecnologia vão salvar o planeta».",
            "ACT": "«A mudança começa quando agimos juntos».",
            "APA": "«O meio ambiente não muda nada na minha vida»."}},
    ],
}

REFERENCIAS = """
- Chuliá, E. (1995). La conciencia medioambiental de los españoles en los noventa. *ASP Research Paper*, 12(b).
- Gomera, A. (2008). La conciencia ambiental como herramienta para la educación ambiental. *Universidad de Córdoba*.
- Naess, A. (1973). The shallow and the deep, long-range ecology movement. *Inquiry*, 16(1–4), 95–100.
- O'Riordan, T. (1981). *Environmentalism* (2nd ed.). Pion.
- Stern, P. C. (2000). Toward a coherent theory of environmentally significant behavior. *Journal of Social Issues*, 56(3), 407–424.
- Thompson, S. C. G., & Barton, M. A. (1994). Ecocentric and anthropocentric attitudes toward the environment. *Journal of Environmental Psychology*, 14(2), 149–157.
"""

# ---------------------------------------------------------------------------
# TEXTOS DE LA INTERFAZ / TEXTOS DA INTERFACE
# ---------------------------------------------------------------------------
UI = {
    "pt": {
        "page_title": "Teste de Consciência Ambiental",
        "idioma": "🌐 Idioma",
        "sidebar_titulo": "🌎 Consciência Ambiental",
        "navegacion": "Navegação",
        "pag_inicio": "🏠 Início",
        "pag_test": "📝 Teste",
        "pag_resultados": "📊 Resultados",
        "pag_tipos": "📚 Tipos de consciência",
        "pag_grupo": "👥 Registro do grupo",
        "sidebar_info": "Teste de {n} perguntas de escolha única. Cada resposta soma a um dos 5 tipos; o resultado é expresso em porcentagens que somam 100 %.",
        "ultimo": "Último resultado: {}",
        # Início
        "inicio_titulo": "🌎 Teste de Tipos de Consciência Ambiental",
        "inicio_intro": (
            "A **consciência ambiental** é o conjunto de crenças, valores, emoções e "
            "comportamentos que uma pessoa tem em relação ao meio ambiente. Nem todas as "
            "pessoas a vivem da mesma forma: umas protegem a natureza por seu valor próprio, "
            "outras pelo bem-estar humano, outras confiam na tecnologia, outras partem para "
            "a ação e outras se mostram indiferentes.\n\n"
            "Este teste identifica **qual combinação de tipos** descreve melhor a sua forma "
            "de se relacionar com o meio ambiente, expressa em **porcentagens que somam 100 %**."
        ),
        "como_funciona": "Como funciona?",
        "pasos": (
            "1. Responda às **{n} perguntas**; em cada uma, escolha a opção com a qual você mais se identifica.\n"
            "2. Cada opção corresponde a um tipo de consciência ambiental (a ordem das opções é embaralhada).\n"
            "3. Cada resposta vale **{v} %**; no final você verá seu perfil em porcentagens.\n"
            "4. Confira seus gráficos, o tipo dominante, suas características e recomendações.\n"
            "5. Baixe seu relatório em HTML ou CSV e, se trabalhar com um grupo, veja o **Registro do grupo**."
        ),
        "comenzar": "Começar o teste ➜",
        "aviso": (
            "Teste orientativo com fins educacionais, baseado nas tipologias de Thompson e Barton (1994), "
            "O'Riordan (1981) e Stern (2000). Não substitui um instrumento psicométrico validado."
        ),
        # Teste
        "test_titulo": "📝 Teste de consciência ambiental",
        "test_caption": "Em cada pergunta, escolha a opção que melhor representa você. Não há respostas certas ou erradas.",
        "datos": "👤 Dados do participante (opcional)",
        "nombre": "Nome",
        "edad": "Idade",
        "ocupacion": "Ocupação / série",
        "ph_nombre": "Participante",
        "ph_ocupacion": "Estudante, professor(a)…",
        "participante": "Participante",
        "avance": "Progresso: {a} de {n} perguntas",
        "pregunta": "Pergunta {}",
        "ver_resultados": "✅ Ver meus resultados",
        "reiniciar": "🔄 Reiniciar teste",
        "faltan": "Faltam responder as perguntas: {}",
        # Resultados
        "res_titulo": "📊 Resultados de {}",
        "res_vacio_titulo": "📊 Resultados",
        "res_vacio": "Você ainda não completou o teste.",
        "ir_test": "Ir para o teste ➜",
        "res_meta": "Data: {f} · Idade: {e} · Ocupação: {o}",
        "tu_tipo": "Seu tipo de consciência ambiental dominante é",
        "m_dom": "Tipo dominante",
        "m_seg": "Segundo tipo",
        "m_indice": "Índice de compromisso",
        "m_perfil": "Tipo de perfil",
        "indice_nota": "Índice de compromisso ambiental = 100 % − porcentagem Apática/Indiferente.",
        "tabla_titulo": "📋 Tabela de resultados",
        "col_tipo": "Tipo",
        "col_n": "N.º de respostas",
        "col_pct": "Porcentagem (%)",
        "total": "Total",
        "caract_dom": "Características do seu tipo dominante: {}",
        "lbl_caract": "Características",
        "lbl_fort": "Pontos fortes",
        "lbl_mejorar": "Aspectos a melhorar",
        "lbl_recom": "Recomendações",
        "recom_para_ti": "Recomendações para você",
        "otros_tipos": "🔎 Seus outros tipos",
        "ver_respuestas": "🧾 Ver minhas respostas",
        "col_num": "N.º",
        "col_preg": "Pergunta",
        "col_resp": "Resposta",
        "descargas": "⬇️ Downloads",
        "dl_html": "📄 Relatório completo (HTML)",
        "dl_csv": "📊 Resultados (CSV)",
        "otra_vez": "🔄 Fazer o teste novamente",
        "archivo_informe": "relatorio_consciencia_ambiental",
        "archivo_resultados": "resultados",
        # Perfil e índice
        "perfil_marcado": "Perfil marcante",
        "perfil_mixto": "Perfil misto",
        "perfil_predominante": "Perfil predominante",
        "txt_marcado": "Sua consciência ambiental é claramente **{a}**: metade ou mais das suas respostas apontam para este tipo.",
        "txt_mixto": "Você tem um perfil **misto** entre **{a}** e **{b}**, com pesos muito parecidos.",
        "txt_predominante": "Predomina o tipo **{a}**, com traços secundários do tipo **{b}**.",
        "nivel_alto": "Alto",
        "nivel_medio": "Médio",
        "nivel_bajo": "Baixo",
        "nivel_muy_bajo": "Muito baixo",
        # Gráficos
        "g_dona": "Distribuição da sua consciência ambiental (100 %)",
        "g_barras": "Porcentagem por tipo",
        "g_apilado": "Seu perfil em uma única barra (100 %)",
        "g_tu_perfil": "Seu perfil",
        "g_indicador": "Índice de compromisso ambiental",
        "g_prom": "Perfil médio do grupo (100 %)",
        "g_dom_count": "Quantidade de pessoas por tipo dominante",
        "g_x_dom": "Tipo dominante",
        "g_y_personas": "N.º de pessoas",
        "g_comp": "Comparação de perfis por pessoa (cada barra soma 100 %)",
        # Tipos
        "tipos_titulo": "📚 Tipos de consciência ambiental",
        "tipos_intro": "Conheça as características dos cinco tipos que este teste mede.",
        "referencia": "Referência: {}",
        "referencias": "Referências",
        # Grupo
        "grupo_titulo": "👥 Registro do grupo",
        "grupo_caption": (
            "Cada teste concluído nesta sessão é adicionado aqui. Útil para aplicar o teste "
            "a várias pessoas no mesmo dispositivo (sala de aula, oficina, empresa). Baixe o CSV "
            "antes de fechar a página; você pode carregá-lo depois para continuar."
        ),
        "cargar": "Carregar um registro anterior (CSV baixado deste aplicativo)",
        "cargados": "Foram carregados {} registros.",
        "error_csv": "Não foi possível ler o arquivo. Use um CSV baixado deste aplicativo.",
        "grupo_vacio": "Ainda não há resultados registrados nesta sessão.",
        "personas": "Pessoas avaliadas",
        "dl_grupo": "⬇️ Baixar registro do grupo (CSV)",
        "borrar": "🗑️ Apagar registro desta sessão",
        "archivo_grupo": "registro_grupo_consciencia_ambiental",
        # Colunas
        "c_fecha": "Data",
        "c_nombre": "Nome",
        "c_edad": "Idade",
        "c_ocupacion": "Ocupação",
        "c_dominante": "Tipo dominante",
        "c_indice": "Índice de compromisso (%)",
        # Relatório
        "inf_titulo": "🌎 Relatório de Consciência Ambiental",
        "inf_dominante": "Tipo dominante",
        "inf_resultados": "Resultados",
        "inf_graficos": "Gráficos",
        "inf_caract": "Características de cada tipo",
        "inf_indice": "Índice de compromisso ambiental",
        "footer": "🌱 Teste de Tipos de Consciência Ambiental · Ferramenta educacional desenvolvida com Streamlit.",
    },
}

# ===========================================================================
# APLICATIVO
# ===========================================================================

# Compatibilidad con versiones antiguas y nuevas de Streamlit
_VER = tuple(int(x) for x in st.__version__.split(".")[:2])
ANCHO = {"width": "stretch"} if _VER >= (1, 50) else {"use_container_width": True}

PAGINAS = ["inicio", "test", "resultados", "tipos", "grupo"]
N_PREG = len(PREGUNTAS["pt"])

# ---------------------------------------------------------------------------
# Estado de sesión
# ---------------------------------------------------------------------------
ss = st.session_state
ss.lang = "pt"
ss.setdefault("pagina", "inicio")
ss.setdefault("semilla", random.randint(1, 10_000_000))
ss.setdefault("resultado", None)
ss.setdefault("registro", [])
ss.setdefault("resp", [None] * len(PREGUNTAS["pt"]))
ss.setdefault("datos", {"nombre": "", "edad": None, "ocupacion": ""})

st.set_page_config(page_title=UI[ss.lang]["page_title"], page_icon="🌎", layout="wide")


def L() -> str:
    return ss.lang


def t(clave: str, *args, **kwargs) -> str:
    texto = UI[L()][clave]
    return texto.format(*args, **kwargs) if (args or kwargs) else texto


def tipo(cod: str) -> dict:
    """Datos del tipo en el idioma actual + emoji y color."""
    return {**TIPOS[L()][cod], **TIPOS_BASE[cod]}


def etiqueta(cod: str) -> str:
    return f"{TIPOS_BASE[cod]['emoji']} {TIPOS[L()][cod]['nombre']}"


st.markdown(
    """
    <style>
    .tarjeta {border-radius: 14px; padding: 1.1rem 1.3rem; color: white; margin-bottom: .8rem;}
    .tarjeta h2, .tarjeta h3, .tarjeta p {color: white; margin: 0.2rem 0;}
    .pregunta {font-weight: 600; font-size: 1.05rem; margin-top: .6rem;}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Cálculos
# ---------------------------------------------------------------------------
def porcentajes_100(valores: dict, total: float) -> dict:
    """Convierte valores a porcentajes con 1 decimal que suman exactamente 100."""
    brutos = {c: valores[c] * 100 / total for c in ORDEN}
    red = {c: int(brutos[c] * 10) / 10 for c in ORDEN}
    resto = round(100 - sum(red.values()), 1)
    orden_resid = sorted(ORDEN, key=lambda c: brutos[c] * 10 - int(brutos[c] * 10), reverse=True)
    i = 0
    while resto > 0.05:
        red[orden_resid[i % len(ORDEN)]] += 0.1
        resto -= 0.1
        i += 1
    return {c: round(v, 1) for c, v in red.items()}


def calcular_resultado(respuestas: list) -> dict:
    conteo = {c: 0 for c in ORDEN}
    for r in respuestas:
        conteo[r] += 1
    pct = porcentajes_100(conteo, len(respuestas))
    ranking = sorted(ORDEN, key=lambda c: (-pct[c], ORDEN.index(c)))
    return {"conteo": conteo, "pct": pct, "ranking": ranking}


def interpretar(pct: dict, ranking: list) -> tuple:
    a, b = TIPOS[L()][ranking[0]]["nombre"], TIPOS[L()][ranking[1]]["nombre"]
    p1, p2 = pct[ranking[0]], pct[ranking[1]]
    if p1 >= 50:
        return t("perfil_marcado"), t("txt_marcado", a=a, b=b)
    if p1 - p2 <= 5:
        return t("perfil_mixto"), t("txt_mixto", a=a, b=b)
    return t("perfil_predominante"), t("txt_predominante", a=a, b=b)


def nivel_compromiso(indice: float) -> str:
    if indice >= 80:
        return t("nivel_alto")
    if indice >= 60:
        return t("nivel_medio")
    if indice >= 40:
        return t("nivel_bajo")
    return t("nivel_muy_bajo")


# ---------------------------------------------------------------------------
# Gráficos (Altair: ya viene incluido con Streamlit, no requiere instalación)
# ---------------------------------------------------------------------------
def _df_pct(pct: dict) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "Tipo": [TIPOS[L()][c]["nombre"] for c in ORDEN],
            "Porcentagem": [pct[c] for c in ORDEN],
            "Etiqueta": [f"{pct[c]:.1f} %" for c in ORDEN],
            "orden": list(range(len(ORDEN))),
        }
    )


def _escala() -> alt.Scale:
    return alt.Scale(
        domain=[TIPOS[L()][c]["nombre"] for c in ORDEN],
        range=[TIPOS_BASE[c]["color"] for c in ORDEN],
    )


def _tooltip():
    return [alt.Tooltip("Tipo:N"), alt.Tooltip("Porcentagem:Q", format=".1f")]


def grafico_dona(pct: dict, titulo: str = None):
    df = _df_pct(pct)
    base = alt.Chart(df)
    arco = base.mark_arc(innerRadius=65, outerRadius=115, stroke="white").encode(
        theta=alt.Theta("Porcentagem:Q", stack=True),
        color=alt.Color("Tipo:N", scale=_escala(), legend=None),
        order=alt.Order("orden:Q"),
        tooltip=_tooltip(),
    )
    etiquetas = (
        base.transform_filter("datum.Porcentagem > 0")
        .mark_text(radius=140, fontSize=13, fontWeight="bold")
        .encode(theta=alt.Theta("Porcentagem:Q", stack=True), order=alt.Order("orden:Q"), text="Etiqueta:N")
    )
    centro = alt.Chart(pd.DataFrame({"t": ["100 %"]})).mark_text(fontSize=24, fontWeight="bold").encode(text="t:N")
    return (arco + etiquetas + centro).properties(title=titulo or t("g_dona"), height=360)


def grafico_barras(pct: dict):
    df = _df_pct(pct)
    orden_y = df.sort_values("Porcentagem", ascending=False)["Tipo"].tolist()
    base = alt.Chart(df).encode(
        y=alt.Y("Tipo:N", sort=orden_y, title=None, axis=alt.Axis(labelLimit=220)),
        x=alt.X("Porcentagem:Q", scale=alt.Scale(domain=[0, 100]), title="%"),
    )
    barras = base.mark_bar().encode(color=alt.Color("Tipo:N", scale=_escala(), legend=None), tooltip=_tooltip())
    texto = base.mark_text(align="left", dx=4, fontSize=13).encode(text="Etiqueta:N")
    return (barras + texto).properties(title=t("g_barras"), height=400)


def grafico_apilado(pct: dict):
    df = _df_pct(pct)
    df["Perfil"] = t("g_tu_perfil")
    return (
        alt.Chart(df)
        .mark_bar(size=55)
        .encode(
            x=alt.X("Porcentagem:Q", stack="zero", scale=alt.Scale(domain=[0, 100]), title="%"),
            y=alt.Y("Perfil:N", title=None),
            color=alt.Color("Tipo:N", scale=_escala(), legend=None),
            order=alt.Order("orden:Q"),
            tooltip=_tooltip(),
        )
        .properties(title=t("g_apilado"), height=170)
    )


def grafico_conteo(nombres: list, valores: list):
    df = pd.DataFrame({"Tipo": nombres, "Pessoas": valores})
    tope = max(valores + [1]) + 1
    base = alt.Chart(df).encode(
        y=alt.Y("Tipo:N", sort=nombres, title=t("g_x_dom"), axis=alt.Axis(labelLimit=220)),
        x=alt.X(
            "Pessoas:Q",
            title=t("g_y_personas"),
            scale=alt.Scale(domain=[0, tope]),
            axis=alt.Axis(tickMinStep=1, format="d"),
        ),
    )
    barras = base.mark_bar().encode(color=alt.Color("Tipo:N", scale=_escala(), legend=None), tooltip=["Tipo:N", "Pessoas:Q"])
    texto = base.mark_text(align="left", dx=5, fontSize=13).encode(text="Pessoas:Q")
    return (barras + texto).properties(title=t("g_dom_count"), height=330)


def grafico_comparacion(largo: pd.DataFrame):
    return (
        alt.Chart(largo)
        .mark_bar()
        .encode(
            x=alt.X("Pessoa:N", sort=None, title=t("c_nombre"), axis=alt.Axis(labelAngle=-30)),
            y=alt.Y("Porcentagem:Q", stack="zero", scale=alt.Scale(domain=[0, 100]), title="%"),
            color=alt.Color("Tipo:N", scale=_escala(), legend=None),
            order=alt.Order("orden:Q"),
            tooltip=["Pessoa:N", "Tipo:N", alt.Tooltip("Porcentagem:Q", format=".1f")],
        )
        .properties(title=t("g_comp"), height=420)
    )


def leyenda_html() -> str:
    chips = "".join(
        f"<span style='display:inline-flex;align-items:center;margin:4px 16px 4px 0'>"
        f"<span style='width:14px;height:14px;border-radius:3px;background:{TIPOS_BASE[c]['color']};"
        f"display:inline-block;margin-right:6px'></span>{etiqueta(c)}</span>"
        for c in ORDEN
    )
    return f"<div style='margin:.5rem 0 .3rem 0'>{chips}</div>"


def mostrar(contenedor, grafico):
    contenedor.altair_chart(grafico, **ANCHO)


def mostrar_indice(contenedor, indice: float):
    contenedor.markdown(f"**{t('g_indicador')}**")
    contenedor.markdown(
        f"<div style='font-size:3rem;font-weight:700;color:#1B5E20;margin:.4rem 0'>{indice:.1f} %</div>",
        unsafe_allow_html=True,
    )
    contenedor.progress(min(max(int(round(indice)), 0), 100))
    contenedor.markdown(f"**{nivel_compromiso(indice)}** · {t('indice_nota')}")


# ---------------------------------------------------------------------------
# Registro grupal: columnas en el idioma actual y lectura de CSV en ambos idiomas
# ---------------------------------------------------------------------------
CAMPOS = ["fecha", "nombre", "edad", "ocupacion"]


def columnas(lang: str) -> dict:
    u = UI[lang]
    cols = {"fecha": u["c_fecha"], "nombre": u["c_nombre"], "edad": u["c_edad"], "ocupacion": u["c_ocupacion"]}
    cols.update({c: f"{TIPOS[lang][c]['nombre']} (%)" for c in ORDEN})
    cols.update({"dom": u["c_dominante"], "indice": u["c_indice"]})
    return cols


def registro_df() -> pd.DataFrame:
    df = pd.DataFrame(ss.registro)
    df["dom"] = df["dom"].map(lambda c: TIPOS[L()][c]["nombre"])
    return df.rename(columns=columnas(L()))


def leer_csv_registro(archivo) -> list:
    df = pd.read_csv(archivo, encoding="utf-8-sig")
    inverso, nombre_a_cod = {}, {}
    for lang in UI:
        inverso.update({v: k for k, v in columnas(lang).items()})
        nombre_a_cod.update({TIPOS[lang][c]["nombre"]: c for c in ORDEN})
    df = df.rename(columns=inverso)
    faltantes = set(CAMPOS + ORDEN + ["dom", "indice"]) - set(df.columns)
    if faltantes:
        raise ValueError(faltantes)
    df["dom"] = df["dom"].map(lambda v: nombre_a_cod.get(v, v))
    return df[CAMPOS + ORDEN + ["dom", "indice"]].to_dict("records")


# ---------------------------------------------------------------------------
# Informe HTML descargable
# ---------------------------------------------------------------------------
def lista_html(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def informe_html(res: dict) -> str:
    pct, ranking = res["pct"], res["ranking"]
    dom = tipo(ranking[0])
    nivel, _ = interpretar(pct, ranking)
    filas = "".join(
        f"<tr><td>{etiqueta(c)}</td><td style='text-align:center'>{res['conteo'][c]}</td>"
        f"<td style='text-align:center'><b>{pct[c]:.1f} %</b></td></tr>"
        for c in ranking
    )
    specs = [grafico_dona(pct), grafico_barras(pct), grafico_apilado(pct)]
    vl = alt.SCHEMA_VERSION.lstrip("v").split(".")[0]
    figs = (
        "<script src='https://cdn.jsdelivr.net/npm/vega@5'></script>"
        f"<script src='https://cdn.jsdelivr.net/npm/vega-lite@{vl}'></script>"
        "<script src='https://cdn.jsdelivr.net/npm/vega-embed@6'></script>"
    )
    for k, g in enumerate(specs):
        figs += (
            f"<div id='g{k}' style='width:100%;margin:12px 0'></div>"
            f"<script>vegaEmbed('#g{k}', {g.properties(width=700).to_json()}, {{actions:false}});</script>"
        )
    detalle = ""
    for c in ranking:
        d = tipo(c)
        detalle += f"""
        <div class="tipo" style="border-left:6px solid {d['color']}">
          <h3>{d['emoji']} {d['nombre']} — {pct[c]:.1f} %</h3>
          <p>{d['descripcion']}</p>
          <p><b>{t('lbl_caract')}:</b></p>{lista_html(d['caracteristicas'])}
          <p><b>{t('lbl_fort')}:</b></p>{lista_html(d['fortalezas'])}
          <p><b>{t('lbl_mejorar')}:</b></p>{lista_html(d['mejorar'])}
          <p><b>{t('lbl_recom')}:</b></p>{lista_html(d['recomendaciones'])}
          <p style="font-size:12px;color:#666">{t('referencia', d['referencia'])}</p>
        </div>"""
    meta = t("res_meta", f=res["fecha"], e=res["edad"], o=res["ocupacion"])
    return f"""<!DOCTYPE html>
<html lang="{L()}"><head><meta charset="utf-8">
<title>{t('inf_titulo')} - {res['nombre']}</title>
<style>
body {{font-family: Arial, sans-serif; max-width: 960px; margin: 30px auto; color:#222; padding:0 16px}}
h1 {{color:#1B5E20}} table {{border-collapse: collapse; width:100%}}
td, th {{border:1px solid #ccc; padding:8px}} th {{background:#E8F5E9}}
.tipo {{background:#fafafa; padding:10px 16px; margin:14px 0; border-radius:8px}}
.dom {{background:{dom['color']}; color:white; padding:14px 18px; border-radius:10px}}
</style></head><body>
<h1>{t('inf_titulo')}</h1>
<p><b>{t('nombre')}:</b> {res['nombre']} &nbsp;|&nbsp; {meta}</p>
<div class="dom"><h2>{t('inf_dominante')}: {dom['emoji']} {dom['nombre']} ({pct[ranking[0]]:.1f} %)</h2>
<p>{nivel} · {t('inf_indice')}: {res['indice']:.1f} % ({nivel_compromiso(res['indice'])})</p></div>
<h2>{t('inf_resultados')}</h2>
<table><tr><th>{t('col_tipo')}</th><th>{t('col_n')}</th><th>{t('col_pct')}</th></tr>{filas}
<tr><td><b>{t('total')}</b></td><td style='text-align:center'>{N_PREG}</td><td style='text-align:center'><b>100 %</b></td></tr></table>
<h2>{t('inf_graficos')}</h2>{leyenda_html()}{figs}
<h2>{t('inf_caract')}</h2>{detalle}
<p style="font-size:12px;color:#666">{t('aviso')}</p>
</body></html>"""


# ---------------------------------------------------------------------------
# Callbacks
# ---------------------------------------------------------------------------
def ir_a(pagina: str):
    ss.pagina = pagina


def sufijo() -> str:
    """Sufijo de los controles: cambia con el idioma y con cada test nuevo."""
    return f"{L()}_{ss.semilla}"


def guardar_resp(i: int):
    ss.resp[i] = ss[f"preg_{i}_{sufijo()}"]


def reiniciar_test():
    ss.resp = [None] * N_PREG
    ss.datos = {"nombre": "", "edad": None, "ocupacion": ""}
    ss.resultado = None
    ss.semilla = random.randint(1, 10_000_000)
    ss.pagina = "test"


def enviar_test():
    respuestas = list(ss.resp)
    if any(r is None for r in respuestas):
        return
    res = calcular_resultado(respuestas)
    res.update(
        {
            "nombre": (ss.datos["nombre"] or "").strip() or t("participante"),
            "edad": ss.datos["edad"] or "-",
            "ocupacion": (ss.datos["ocupacion"] or "").strip() or "-",
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "respuestas": respuestas,
            "indice": round(100 - res["pct"]["APA"], 1),
        }
    )
    ss.resultado = res
    ss.registro.append(
        {
            "fecha": res["fecha"],
            "nombre": res["nombre"],
            "edad": res["edad"],
            "ocupacion": res["ocupacion"],
            **{c: res["pct"][c] for c in ORDEN},
            "dom": res["ranking"][0],
            "indice": res["indice"],
        }
    )
    ss.pagina = "resultados"


# ---------------------------------------------------------------------------
# Barra lateral
# ---------------------------------------------------------------------------
with st.sidebar:
    st.title(t("sidebar_titulo"))
    st.markdown(f"**{t('navegacion')}**")
    for p in PAGINAS:
        st.button(
            t(f"pag_{p}"),
            key=f"btn_{p}",
            on_click=ir_a,
            args=(p,),
            type="primary" if ss.pagina == p else "secondary",
            **ANCHO,
        )
    st.divider()
    st.caption(t("sidebar_info", n=N_PREG))
    if ss.resultado:
        st.success(t("ultimo", etiqueta(ss.resultado["ranking"][0])))

pagina = ss.pagina

# ---------------------------------------------------------------------------
# INICIO
# ---------------------------------------------------------------------------
if pagina == "inicio":
    st.title(t("inicio_titulo"))
    st.markdown(t("inicio_intro"))
    for col, c in zip(st.columns(5), ORDEN):
        d = tipo(c)
        col.markdown(
            f"<div class='tarjeta' style='background:{d['color']}'>"
            f"<h3>{d['emoji']}</h3><p><b>{d['nombre']}</b></p></div>",
            unsafe_allow_html=True,
        )
    st.subheader(t("como_funciona"))
    st.markdown(t("pasos", n=N_PREG, v=f"{100 / N_PREG:.0f}"))
    st.button(t("comenzar"), type="primary", on_click=ir_a, args=("test",))
    st.info(t("aviso"))

# ---------------------------------------------------------------------------
# TEST
# ---------------------------------------------------------------------------
elif pagina == "test":
    st.title(t("test_titulo"))
    st.caption(t("test_caption"))

    with st.expander(t("datos"), expanded=True):
        c1, c2, c3 = st.columns([2, 1, 2])
        ss.datos["nombre"] = c1.text_input(
            t("nombre"), value=ss.datos["nombre"], key=f"nombre_{sufijo()}", placeholder=t("ph_nombre")
        )
        ss.datos["edad"] = c2.number_input(
            t("edad"), min_value=5, max_value=100, value=ss.datos["edad"], step=1, key=f"edad_{sufijo()}"
        )
        ss.datos["ocupacion"] = c3.text_input(
            t("ocupacion"), value=ss.datos["ocupacion"], key=f"ocupacion_{sufijo()}", placeholder=t("ph_ocupacion")
        )

    respondidas = sum(r is not None for r in ss.resp)
    st.progress(respondidas / N_PREG, text=t("avance", a=respondidas, n=N_PREG))

    for i, preg in enumerate(PREGUNTAS[L()]):
        claves = ORDEN.copy()
        random.Random(ss.semilla + i).shuffle(claves)
        st.markdown(f"<div class='pregunta'>{i + 1}. {preg['texto']}</div>", unsafe_allow_html=True)
        st.radio(
            t("pregunta", i + 1),
            options=claves,
            format_func=lambda k, p=preg: p["opciones"][k],
            index=claves.index(ss.resp[i]) if ss.resp[i] in claves else None,
            key=f"preg_{i}_{sufijo()}",
            on_change=guardar_resp,
            args=(i,),
            label_visibility="collapsed",
        )

    st.divider()
    faltan = [str(i + 1) for i in range(N_PREG) if ss.resp[i] is None]
    c1, c2 = st.columns(2)
    c1.button(t("ver_resultados"), type="primary", disabled=bool(faltan), on_click=enviar_test, **ANCHO)
    c2.button(t("reiniciar"), on_click=reiniciar_test, **ANCHO)
    if faltan:
        st.warning(t("faltan", ", ".join(faltan)))

# ---------------------------------------------------------------------------
# RESULTADOS
# ---------------------------------------------------------------------------
elif pagina == "resultados":
    res = ss.resultado
    if not res:
        st.title(t("res_vacio_titulo"))
        st.info(t("res_vacio"))
        st.button(t("ir_test"), type="primary", on_click=ir_a, args=("test",))
    else:
        pct, ranking = res["pct"], res["ranking"]
        dom, seg = tipo(ranking[0]), tipo(ranking[1])
        nivel, texto = interpretar(pct, ranking)

        st.title(t("res_titulo", res["nombre"]))
        st.caption(t("res_meta", f=res["fecha"], e=res["edad"], o=res["ocupacion"]))
        st.markdown(
            f"<div class='tarjeta' style='background:{dom['color']}'>"
            f"<p>{t('tu_tipo')}</p>"
            f"<h2>{dom['emoji']} {dom['nombre']} — {pct[ranking[0]]:.1f} %</h2>"
            f"<p>{dom['descripcion']}</p></div>",
            unsafe_allow_html=True,
        )

        m1, m2, m3 = st.columns(3)
        m1.metric(t("m_dom"), dom["nombre"], f"{pct[ranking[0]]:.1f} %")
        m2.metric(t("m_seg"), seg["nombre"], f"{pct[ranking[1]]:.1f} %")
        m3.metric(t("m_indice"), f"{res['indice']:.1f} %", nivel_compromiso(res["indice"]))
        st.markdown(f"**{nivel}:** {texto}")
        st.markdown(leyenda_html(), unsafe_allow_html=True)

        g1, g2 = st.columns(2)
        mostrar(g1, grafico_dona(pct))
        mostrar(g2, grafico_barras(pct))
        g3, g4 = st.columns([2, 1])
        mostrar(g3, grafico_apilado(pct))
        mostrar_indice(g4, res["indice"])

        st.subheader(t("tabla_titulo"))
        tabla = pd.DataFrame(
            {
                t("col_tipo"): [etiqueta(c) for c in ranking],
                t("col_n"): [res["conteo"][c] for c in ranking],
                t("col_pct"): [pct[c] for c in ranking],
            }
        )
        tabla.loc[len(tabla)] = [t("total"), N_PREG, round(sum(pct.values()), 1)]
        st.dataframe(tabla, hide_index=True, **ANCHO)

        st.subheader(f"{dom['emoji']} " + t("caract_dom", dom["nombre"]))
        a, b, c = st.columns(3)
        a.markdown(f"**{t('lbl_caract')}**\n\n" + "\n".join(f"- {x}" for x in dom["caracteristicas"]))
        b.markdown(f"**{t('lbl_fort')}**\n\n" + "\n".join(f"- {x}" for x in dom["fortalezas"]))
        c.markdown(f"**{t('lbl_mejorar')}**\n\n" + "\n".join(f"- {x}" for x in dom["mejorar"]))
        st.success(f"**{t('recom_para_ti')}**\n\n" + "\n".join(f"- {x}" for x in dom["recomendaciones"]))

        st.subheader(t("otros_tipos"))
        for cod in ranking[1:]:
            d = tipo(cod)
            with st.expander(f"{d['emoji']} {d['nombre']} — {pct[cod]:.1f} %"):
                st.markdown(d["descripcion"])
                st.markdown(f"**{t('lbl_caract')}:**\n" + "\n".join(f"- {x}" for x in d["caracteristicas"]))
                st.markdown(f"**{t('lbl_recom')}:**\n" + "\n".join(f"- {x}" for x in d["recomendaciones"]))

        with st.expander(t("ver_respuestas")):
            preguntas = PREGUNTAS[L()]
            det = pd.DataFrame(
                {
                    t("col_num"): range(1, N_PREG + 1),
                    t("col_preg"): [p["texto"] for p in preguntas],
                    t("col_resp"): [preguntas[i]["opciones"][r] for i, r in enumerate(res["respuestas"])],
                    t("col_tipo"): [TIPOS[L()][r]["nombre"] for r in res["respuestas"]],
                }
            )
            st.dataframe(det, hide_index=True, **ANCHO)

        st.subheader(t("descargas"))
        arch = "".join(ch for ch in res["nombre"] if ch.isalnum() or ch in " _-").strip().replace(" ", "_") or "participante"
        d1, d2, d3 = st.columns(3)
        d1.download_button(
            t("dl_html"),
            data=informe_html(res).encode("utf-8"),
            file_name=f"{t('archivo_informe')}_{arch}.html",
            mime="text/html",
            **ANCHO,
        )
        d2.download_button(
            t("dl_csv"),
            data=tabla.to_csv(index=False).encode("utf-8-sig"),
            file_name=f"{t('archivo_resultados')}_{arch}.csv",
            mime="text/csv",
            **ANCHO,
        )
        d3.button(t("otra_vez"), on_click=reiniciar_test, **ANCHO)

# ---------------------------------------------------------------------------
# TIPOS
# ---------------------------------------------------------------------------
elif pagina == "tipos":
    st.title(t("tipos_titulo"))
    st.markdown(t("tipos_intro"))
    for cod in ORDEN:
        d = tipo(cod)
        st.markdown(
            f"<div class='tarjeta' style='background:{d['color']}'>"
            f"<h3>{d['emoji']} {d['nombre']}</h3><p>{d['descripcion']}</p></div>",
            unsafe_allow_html=True,
        )
        a, b, c, e = st.columns(4)
        a.markdown(f"**{t('lbl_caract')}**\n\n" + "\n".join(f"- {x}" for x in d["caracteristicas"]))
        b.markdown(f"**{t('lbl_fort')}**\n\n" + "\n".join(f"- {x}" for x in d["fortalezas"]))
        c.markdown(f"**{t('lbl_mejorar')}**\n\n" + "\n".join(f"- {x}" for x in d["mejorar"]))
        e.markdown(f"**{t('lbl_recom')}**\n\n" + "\n".join(f"- {x}" for x in d["recomendaciones"]))
        st.caption(t("referencia", d["referencia"]))
        st.divider()
    st.subheader(t("referencias"))
    st.markdown(REFERENCIAS)

# ---------------------------------------------------------------------------
# REGISTRO GRUPAL
# ---------------------------------------------------------------------------
elif pagina == "grupo":
    st.title(t("grupo_titulo"))
    st.caption(t("grupo_caption"))

    subido = st.file_uploader(t("cargar"), type="csv")
    if subido is not None and ss.get("csv_cargado") != subido.file_id:
        try:
            previos = leer_csv_registro(subido)
            ss.registro = previos + ss.registro
            ss.csv_cargado = subido.file_id
            st.success(t("cargados", len(previos)))
        except Exception:
            st.error(t("error_csv"))

    if not ss.registro:
        st.info(t("grupo_vacio"))
    else:
        df = registro_df()
        cols = columnas(L())
        st.metric(t("personas"), len(df))
        st.dataframe(df, hide_index=True, **ANCHO)

        crudo = pd.DataFrame(ss.registro)
        prom = porcentajes_100({c: float(crudo[c].mean()) for c in ORDEN}, 100)

        st.markdown(leyenda_html(), unsafe_allow_html=True)
        g1, g2 = st.columns(2)
        mostrar(g1, grafico_dona(prom, t("g_prom")))

        nombres = [TIPOS[L()][c]["nombre"] for c in ORDEN]
        conteo = [int((crudo["dom"] == c).sum()) for c in ORDEN]
        mostrar(g2, grafico_conteo(nombres, conteo))

        if len(crudo) > 1:
            filas = []
            for i, fila in crudo.iterrows():
                for k, c in enumerate(ORDEN):
                    filas.append(
                        {
                            "Pessoa": f"{i + 1}. {fila['nombre']}",
                            "Tipo": TIPOS[L()][c]["nombre"],
                            "Porcentagem": float(fila[c]),
                            "orden": k,
                        }
                    )
            mostrar(st, grafico_comparacion(pd.DataFrame(filas)))

        c1, c2 = st.columns(2)
        c1.download_button(
            t("dl_grupo"),
            data=df.to_csv(index=False).encode("utf-8-sig"),
            file_name=f"{t('archivo_grupo')}.csv",
            mime="text/csv",
            **ANCHO,
        )
        if c2.button(t("borrar"), **ANCHO):
            ss.registro = []
            ss.pop("csv_cargado", None)
            st.rerun()

st.markdown("---")
st.caption(t("footer"))
