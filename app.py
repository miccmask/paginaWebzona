import streamlit as st 
st.title("Página Web do cara mais irado que tem") 
st.write("Bem-vindo!")

st.header("Sobre mim")
st.write("Meu nome é Guilherme, tenho 18 anos e como pode ver, sou Brasileiro.")
st.write("Atualmente moro em Ponta Porã, MS. Porém eu nasci em Campo Grande.")
st.write("Utilizo a internet com frequência, e tento fazer de bom uso dela.")
st.write("Tenho amigos próximos tanto pessoalmente quanto pessoas que conheci na internet.")
st.write("Tenho uma irmã mais velha com quem sou próximo.")

st.header("Uma imagem pra me representar aí.") 
st.image("foto.png", width=250)

st.header("Minha formação")
st.write("Curso: Técnico Integrado em Informática.")
st.write("Instituição: IFMS")
st.write("Semestre: 6")
st.write("Lista de discplinas que possuo mais afinidade: Banco de Dados, Redes e Informática Básica.")

st.header("Minhas habilidades e interesses")
st.write("top 1 player de ultrakill no recinto de MS(uau)")
st.write("Artista amador")
st.write("Já treinei Muay Thai e Judô")
st.write("Gosto de jogar com frequência")
st.write("Desenhar é um costume ocasional que possuo")
st.write("E gosto de assistir séries com a minha irmã")
st.write("A área de informática que eu me sentiria mais confortável e a de desenvolvimento de jogos digitais")

st.header("Conheça o visitante")
nome = st.text_input("Qual é o seu nome?")
idade = st.text_input("Quantos anos tem?")
cursos = ["Informática", "Agricultura", "Administração"]
escolha = st.selectbox("Curso de escolha", cursos)
mensagem = st.text_area("Digite uma mensagem: ")
# A próxima seção vai pegar os dados do visitante da página 
# através do formulário feito com st.text_input e etc
# que ao pressionar o botão de exibir informações mostrará os dados
# enviados pelo visitante, junto de mensagens
informações = [nome, idade, escolha, mensagem]
if st.button("Exibir informações"): 
    if informações:
        st.write("Nome:", nome)
        st.write("Idade:", idade)
        if idade >= 18: 
         st.success("Você é maior de idade!") 
        else: 
         st.warning("Você é menor de idade!")
        st.write("Curso de escolha:", escolha)
        st.write("Mensagem:", mensagem) 
else: 
 st.warning("Você não mandou informações o suficiente.")

st.header("Calculadora")
# A calculadora, parecida com o formulário anterior
# Utiliza de st.number_input para receber 2 números
# Que então são utilizados para as operações ncessárias
# Selecionadas através de um st.select_box
numero1 = st.number_input("Digite um número")
numero2 = st.number_input("Digite outro número")
operações = ["Adição", "Subtração", "Multiplicação", "Divisão"]
escolha = st.selectbox("Escolha uma operação", operações)
# O botão, ao ser pressionado, executa uma seção de if e else
# Na qual identifica a operação escolhida pelo visitante
# E então faz o cálculo. Caso divisão seja escolhida,
# Um if extra é incluso para identificar se o segundo número (o divisor)
# É zero, que no caso de ser, avisa o usuário e para a operação. Caso contrário, o resultado é apresentado
if st.button("Calcular"):
    if escolha == "Adição":
     resultado = numero1 + numero2
     st.success(f"Resultado: **{resultado}**")
    if escolha == "Subtração":
     resultado = numero1 - numero2
     st.success(f"Resultado: **{resultado}**")
    if escolha == "Multiplicação":
     resultado = numero1 * numero2
     st.success(f"Resultado: **{resultado}**")
    if escolha == "Divisão":
     if numero2 == 0:
      st.warning("Não dá para dividir por zero.")
      st.stop()
     else:    
      resultado = numero1 / numero2
      st.success(f"Resultado: **{resultado}**")
      
