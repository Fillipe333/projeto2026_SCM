"""Módulo de gestão de pedidos do projeto projeto2026_SCM.

Autor: Fillipe Cunha Pereira
Descrição: permite cadastrar pedidos, alterar o status e listar o resumo.
"""
from datetime import datetime

STATUS_VALIDOS = ("ABERTO", "EM_PRODUCAO", "ENTREGUE", "CANCELADO")


class Pedido:
    """Representa um pedido solicitado por um cliente."""

    def __init__(self, codigo, cliente, valor):
        self.codigo = codigo
        self.cliente = cliente
        self.valor = valor
        self.status = "ABERTO"
        self.criado_em = datetime.now().strftime("%d/%m/%Y %H:%M")

    def __str__(self):
        return (f"#{self.codigo:03d} | {self.cliente:<12} | "
                f"R$ {self.valor:>8.2f} | {self.status}")


class GestaoPedidos:
    """Controla o conjunto de pedidos em memória."""

    def __init__(self):
        self.pedidos = {}

    def cadastrar(self, cliente, valor):
        codigo = len(self.pedidos) + 1
        self.pedidos[codigo] = Pedido(codigo, cliente, valor)
        return self.pedidos[codigo]

    def alterar_status(self, codigo, novo_status):
        if novo_status not in STATUS_VALIDOS:
            raise ValueError(f"Status inválido: {novo_status}")
        self.pedidos[codigo].status = novo_status

    def total_por_status(self, status):
        return sum(p.valor for p in self.pedidos.values() if p.status == status)

    def listar(self):
        for pedido in self.pedidos.values():
            print(pedido)


if __name__ == "__main__":
    sistema = GestaoPedidos()
    sistema.cadastrar("Ana Souza", 150.00)
    sistema.cadastrar("Bruno Lima", 89.90)
    sistema.cadastrar("Carla Dias", 230.50)
    sistema.alterar_status(2, "EM_PRODUCAO")
    sistema.alterar_status(3, "ENTREGUE")
    print("=== Pedidos cadastrados ===")
    sistema.listar()
    print(f"Total entregue: R$ {sistema.total_por_status('ENTREGUE'):.2f}")
