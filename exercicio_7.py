def main ():
    texto = 'A jornada do conhecimento humano é um percurso longo e sinuoso que atravessa séculos de descobertas constantes. Desde os primórdios, quando os primeiros grupos buscavam entender o fogo, até a era digital atual, o desejo de aprender permanece como o motor principal da nossa espécie. Olhamos para o céu e imaginamos estrelas, mas também olhamos para dentro de nós mesmos em busca de respostas sobre a nossa própria existência e propósito. A tecnologia, nesse contexto, surge como uma ferramenta poderosa que amplia nossas capacidades naturais. Ela não substitui o pensamento, mas oferece novos caminhos para que a mente possa explorar territórios antes inacessíveis. No entanto, o excesso de informação pode gerar um silêncio barulhento, onde a sabedoria se perde no meio de tantos dados desconexos. É preciso filtrar o que é essencial. A criatividade é o que nos diferencia das máquinas puramente lógicas. Enquanto um algoritmo processa padrões, o ser humano é capaz de romper esses padrões para criar algo inteiramente novo. Esse salto criativo é o que chamamos de inspiração, um lampejo de genialidade que nasce da observação atenta do cotidiano. Muitas vezes, as melhores ideias surgem quando permitimos que a mente descanse e divague sem rumo. O ócio criativo não é perda de tempo, mas sim o terreno fértil onde as sementes da inovação começam a brotar. Sem esse espaço para o respiro, a produtividade torna-se apenas uma repetição mecânica de tarefas sem alma. Precisamos falar sobre a comunicação. Em um mundo conectado, falamos mais, porém nem sempre nos comunicamos melhor. As palavras possuem um peso imenso. Elas podem construir pontes sólidas entre culturas distantes ou erguer muros intransponíveis de mal-entendido. Escolher cada palavra com cuidado é um exercício de empatia e inteligência. Quando escrevemos, deixamos um rastro da nossa consciência no tempo. Esse registro é o que permite que gerações futuras compreendam quem fomos e o que valorizamos. A literatura, a ciência e a filosofia são as âncoras que nos mantêm presos à nossa humanidade em tempos de incerteza crescente. O aprendizado contínuo é a única forma de nos mantermos relevantes em um cenário que muda com uma velocidade impressionante. O que sabíamos ontem pode não ser mais suficiente para resolver os problemas de amanhã. Essa humildade intelectual de reconhecer que ainda há muito a aprender é o segredo dos grandes mestres. Eles nunca param de questionar. Para eles, cada dúvida é um convite para uma nova pesquisa. O conhecimento não é um destino final, mas um horizonte que se afasta conforme caminhamos em sua direção. E isso não é frustrante; é, na verdade, o que torna a vida interessante e cheia de possibilidades infinitas. Ao analisarmos a relação entre o homem e a máquina, percebemos que estamos entrando em uma nova fase da história. A inteligência artificial agora colabora conosco na criação de textos, imagens e soluções complexas. Essa parceria deve ser pautada pela ética e pela responsabilidade. Não podemos delegar a nossa consciência para os sistemas que criamos. O discernimento humano continua sendo o filtro final para garantir que o progresso técnico caminhe de mãos dadas com o bem-estar social. Afinal, de que serve a tecnologia se ela não for capaz de melhorar a qualidade de vida de todas as pessoas do planeta? A natureza também nos ensina lições valiosas sobre resiliência e adaptação. Uma árvore não cresce da noite para o dia; ela enfrenta tempestades, secas e invernos rigorosos antes de alcançar sua plenitude. Nós também precisamos de tempo para amadurecer nossas visões de mundo. A pressa é inimiga da profundidade. Em uma sociedade que exige resultados imediatos, ter a paciência de cultivar um projeto a longo prazo é um ato de resistência. A persistência é a qualidade que separa os sonhadores dos realizadores. Quem persiste entende que o fracasso é apenas um degrau necessário na escada que leva ao sucesso esperado. A educação deveria ser o pilar de qualquer sociedade que almeja o desenvolvimento real. Educar não é apenas transmitir fatos, mas sim ensinar a pensar de forma crítica e independente. Um cidadão bem informado é capaz de tomar decisões que beneficiam a coletividade. Quando investimos em cultura e ensino, estamos garantindo um futuro mais justo e equilibrado. A arte, em suas diversas formas, também desempenha um papel fundamental nesse processo. Ela nos permite sentir o que o outro sente, quebrando barreiras de preconceito e indiferença. Através de um quadro, de uma música ou de um livro, conseguimos acessar experiências que nunca vivemos pessoalmente. A busca pelo equilíbrio entre a vida profissional e pessoal é outro desafio contemporâneo. Trabalhamos para viver, mas muitas vezes acabamos vivendo apenas para trabalhar. É essencial encontrar momentos de lazer e desconexão para preservar a saúde mental. Estar presente no agora, aproveitando a companhia de quem amamos, é o que realmente dá sentido à nossa trajetória. As conquistas materiais têm seu valor, mas as memórias afetivas são o verdadeiro patrimônio que acumulamos ao longo dos anos. Ninguém se lembra dos relatórios que preencheu, mas todos lembram das risadas compartilhadas em uma tarde de domingo ensolarada. Concluir um texto extenso exige fôlego e clareza de pensamento para não perder o fio da meada. Cada parágrafo deve se conectar ao anterior, formando uma tapeçaria lógica de ideias. A escrita é uma arte de tecer significados. Ao chegar ao fim deste longo relato, percebemos que o tema central é a própria experiência humana em toda a sua complexidade. Somos seres curiosos, criativos, sociais e em constante evolução. O futuro é uma página em branco que escrevemos coletivamente a cada dia, com cada escolha e cada palavra que decidimos utilizar para descrever o nosso mundo. Portanto, que possamos seguir adiante com coragem para enfrentar o desconhecido e sabedoria para valorizar o que já conquistamos. A vida é um presente precioso que merece ser vivido com intensidade, ética e muita paixão por tudo aquilo que fazemos. Se cada um de nós contribuir com uma pequena parte de bondade e inovação, o resultado final será uma obra coletiva de imenso valor para as futuras gerações que ainda estão por vir neste grande palco da história. Que o nosso legado seja de construção, união e luz constante para todos os que buscam um caminho melhor sob o sol. Assim, finalizamos esta reflexão com a certeza de que o aprendizado nunca termina enquanto houver curiosidade no coração.'

    texto = texto.lower()
    palavra = []
    biblioteca_palavras = {}

    for i in texto:
        if i.isalpha():
            palavra.append(i)
        else:
            palavra_pronta = "".join(palavra)
            if palavra_pronta != "":
                if palavra_pronta not in biblioteca_palavras:
                    biblioteca_palavras[palavra_pronta] = 1
                else:
                    biblioteca_palavras[palavra_pronta] += 1
            palavra = []

    palavra_pronta = "".join(palavra)
    print(palavra_pronta)
    if palavra_pronta != "":
        if palavra_pronta not in biblioteca_palavras:
            biblioteca_palavras[palavra_pronta] = 1
        else:
            biblioteca_palavras[palavra_pronta] += 1

    for i in range(3):
        mais_repetida = max(biblioteca_palavras.values())

        top_1 = [palavra for palavra in biblioteca_palavras.items() if palavra[1] == mais_repetida]

        for palavra in top_1:
            biblioteca_palavras.pop(palavra[0])

        print(
            f"Top 1 -> {top_1}" if i == 0 else
            f"Top 2 -> {top_1}" if i == 1 else
            f"Top 3 -> {top_1}"
        )

main()