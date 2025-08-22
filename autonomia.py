kmp = 0
l = 0
g = 6.34
a = 4.13
print("Qual combustível você usa no seu carro? aperte 1 para gasolina e 2 para alccol")
comb = int(input())
print("quantos litros você abasteceu?")
l = int(input())
print("Quantos kms você percorreu?")
kmp = int(input())
auto = float(kmp) / l
prGas = g * l
prAl = a * l
eco = prGas - prAl
if comb == 1:
    print("A autonomia do seu carro foi de " + str(auto) + " km/l, gastando " + str(prGas) + " Reais")
else:
    print("A autonomia do seu carro foi de " + str(auto) + " km/l gastando " + str(prAl) + " Reais. Você economizou " + str(eco) + " reais por ter usado àlcool")