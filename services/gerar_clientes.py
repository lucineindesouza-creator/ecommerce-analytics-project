""" Serviço responsável pela criação de clientes. """

import random
from datetime import date
from models.cliente import Cliente
from  faker import Faker
fake = Faker("pt_BR")


from datetime import date
from models.cliente import Cliente

class GeradorClientes:
    """ Classe responsável por gerar clientes para o sistema. """

    def gerar_clientes(self, quantidade: int = 2) -> list[Cliente]:
        """ Gera uma lista de clientes gerados. """

        clientes: list[Cliente] = []

        for id_cliente in range(1, quantidade + 1):

            cliente = Cliente(
                id_cliente=id_cliente,
                nome=fake.name(),
                idade=random.randint(18, 75),
                sexo=random.choice(["Masculino", "Feminino"]),
                email=fake.email(),
                telefone=fake.phone_number(),
                cidade=fake.city(),
                estado=fake.state_abbr(),
                data_cadastro=date.today()
            )

            clientes.append(cliente)

        return clientes