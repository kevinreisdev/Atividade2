import streamlit as st
import random


st.title("Aula")
temperatura = st.number_input("Digite a temperatura para converter: ")

if st.button("CONVERTER PARA F") and temperatura:
    calculo = (temperatura * 1.8) + 32
    st.info(calculo)

elif st.button("CONVERTER PARA C") and temperatura:
    calculo = (temperatura - 32) / 1.8
    st.info(calculo)


######
# temperatura  = st.number_input('CONVERSOR DE TEMPERATURA')
# if st.button('CONVERTER PARA F°') and temperatura:
#    calculo =  (temperatura * 1.8) + 32
#    st.info(calculo)
# elif st.button('CONVERTER PARA C°') and temperatura:
#    calculo =  (temperatura - 32) / 1.8
#    st.info(calculo)      
# # ctrl + aspas


#GERADOR DE SENHAS
st.divider()
st.title("Gerador de senhas")
st.write("Gere senhas de forma personalizada...")

letters = ["a", "b", "c", "d", "e"]
numbers = ["111","333", "4545", "1231245", "121", "4545", "454"]
letters_uppercase = ["Z", "X", "O", "P", "J", "K"]
names = ["ana", "karla", "josep", "luisdy", "marcoli"]

lm = random.choice(letters)
num = random.choice(numbers)
lms = random.choice(letters_uppercase)
nome = random.choice(names)

st.write(f'{lm}{num}{lms}{nome}')


#CADASTRO SIMPLES
st.divider()
st.title("Cadastro simples")
st.write("Faça o seu cadastro...")

nome = st.text_input("Seu nome")
sobrenome = st.text_input("Seu sobrenome")
idade = st.number_input("Sua idade", value=0)
email = st.text_input("Seu e-mail")

if st.button("Cadastar-se"):
    st.info("Cadastro realizado co sucesso")


#CONTADOR
st.divider()
st.title("Contador")
st.write("Utilize o contador")

n = 0

if st.button("Contador"):
    n += 1
    st.info(n)


#TABUADA
st.divider()
st.title("Tabuada")
st.write("Verifique a tabuada")

n = st.number_input("N: ")

for x in range(1, 11):
    c = n * x
    st.write(n, "x", "=", c)


#PAR OU IMPAR
st.divider()
st.title("Pares ou ímpares")
st.write("Veja se é par ou ímpa")

n2 = st.number_input("Número: ")

if n % 2 == 0:
    st.info("PAR")
else:
    st.info("ÍMPAR")


#MÉDIA DE NÚMEROS
st.divider()
st.title("Média")
st.write("Veja as médias")

n3 = st.number_input("Nota 1: ")
n4 = st.number_input("Nota 2: ")
n5 = st.number_input("Nota 3: ")

media = (n3+n4+n5) / 3
st.info(media)


#SORTEADOR DE NOMES
st.divider()
st.title("Sorteador de nomes")
st.write("Sorteie algum nome")

nome = ["Ana", "Fernanda", "Paula", "Juliana", "Henrique"]

if st.button("Sortear"):
    sorteio = random.choice(nome)
    st.warning(sorteio)