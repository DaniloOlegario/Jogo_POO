import random

class Personagem:
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida


    def atacar(self):
        dano = 10
        if random.random() < 0.20:
            dano *= 2
            print(f'CRÍTICO {self.nome} causou o dobro de dano!')
        return dano
    
    def sofrer_dano(self, dano):
        self.vida -= dano
        if self.vida < 0:
            self.vida = 0
        print(f'{self.nome} sofreu {dano} de dano. Vida agora: {self.vida}')


    def curar(self, quantidade):
        if self.esta_vivo():
            self.vida += quantidade
            print(f'{self.nome} usou poção e curou {quantidade}. Vida: {self.vida}')


    def esta_vivo(self):
        return self.vida > 0
    
    
class Guerreiro(Personagem):
    def __init__(self, nome, vida, forca):
        super().__init__(nome, vida)
        self.forca = forca

    def atacar(self):
        dano = self.forca
        if random.random() < 0.20:
            dano *= 2
            print(f'CRÍTICO DE ESPADA!')
        print(f'{self.nome} ataca com espada!')
        return dano
        
        
class Mago(Personagem):
    def __init__(self,nome, vida, mana):
        super().__init__(nome, vida)
        self.mana = mana

    def atacar(self):
        if self.mana >= 10:
            self.mana -= 10
            dano = 25
            print(f'{self.nome} lança magia! mana restante: {self.mana}')
        else:
            dano = 5
            print(f'{self.nome} está sem mana e usou um ataque fraco.')

        if random.random() < 0.20:
            dano *= 2
            print('CRÍTICO MÁGICO!')

        return dano
            
        
class Arqueiro(Personagem):
    def __init__(self, nome, vida, flechas):
        super().__init__(nome, vida)
        self.flechas = flechas

    def atacar(self):
        if self.flechas > 0:
            self.flechas -= 1
            dano = 15
            print(f'{self.nome} disparou uma flecha! Restam: {self.flechas}')
        else:
            dano = 5
            print(f'{self.nome} está sem flechas e bateu com o arco!')

        if random.random() < 0.20:
            dano *= 2
            print('CRÍTICO DE PRECISÃO!')
        return dano

def batalha_arena(personagens):
    turno = 1

    while sum(1 for p in personagens if p.esta_vivo()) > 1:
        print(f'\n--- Turno {turno} ---')

        for atacante in personagens:
            if not atacante.esta_vivo():
                continue

            alvos_possiveis = [p for p in personagens if p != atacante and p.esta_vivo()]
            if not alvos_possiveis:
                break

            alvo = random.choice(alvos_possiveis)

            dano = atacante.atacar()
            alvo.sofrer_dano(dano)

            if random.random() < 0.15:
                atacante.curar(15)

        turno += 1

    vencedor = next(p for p in personagens if p.esta_vivo())
    print('\n' + '='*20)
    print(f'O VENCEDOR É: {vencedor.nome}')
    print(f'Vida restante: {vencedor.vida}')
    print('='*20)

g1 = Guerreiro('Shanks', 100, 15)
m1 = Mago('Imu', 80, 50)
a1 = Arqueiro('Usopp', 90, 5)

time = [g1, m1, a1]
batalha_arena(time)

