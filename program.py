#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerenciador de Tabela de Roteamento
Disciplina: Programação de Redes com Python
Funcionalidades: cadastro, busca, análise de rotas e interfaces
Autor: Enock Soares Santos
"""

def criar_tabela_roteamento():
    """
    Função principal para gerenciar a tabela de roteamento.
    Utiliza dicionário com chave (destino) e valor tupla (next_hop, interface, métrica).
    """
    # Dicionário para armazenar as rotas
    tabela_rotas = {}
    
    print("Sistema de Gerenciamento de Tabela de Roteamento")
    print("-" * 50)
    
    while True:
        print("\nOpcoes disponíveis:")
        print("1. Cadastrar nova rota")
        print("2. Exibir tabela de roteamento")
        print("3. Buscar rota específica")
        print("4. Listar interfaces únicas")
        print("5. Calcular média das métricas")
        print("6. Sair")
        
        opcao = input("\nEscolha uma opcao (1-6): ").strip()
        
        if opcao == "1":
            cadastrar_rota(tabela_rotas)
        
        elif opcao == "2":
            exibir_tabela_completa(tabela_rotas)
        
        elif opcao == "3":
            buscar_rota_especifica(tabela_rotas)
        
        elif opcao == "4":
            listar_interfaces_unicas(tabela_rotas)
        
        elif opcao == "5":
            calcular_media_metricas(tabela_rotas)
        
        elif opcao == "6":
            print("Programa finalizado.")
            break
        
        else:
            print("Opcao inválida. Tente novamente.")


def cadastrar_rota(tabela_rotas):
    """
    Cadastra uma nova rota na tabela.
    Verifica duplicatas e permite substituição.
    """
    print("\nCadastro de Nova Rota")
    print("-" * 25)
    
    # Coleta dos dados da rota
    destino = input("Digite a rede de destino (ex: 192.168.1.0/24): ").strip()
    
    if not destino:
        print("Erro: Destino não pode estar vazio.")
        return
    
    # Verifica se a rota já existe
    if destino in tabela_rotas:
        rota_existente = tabela_rotas[destino]
        print(f"\nRota para '{destino}' já existe:")
        print(f"Next Hop: {rota_existente[0]}")
        print(f"Interface: {rota_existente[1]}")
        print(f"Métrica: {rota_existente[2]}")
        
        substituir = input("Deseja substituir a rota existente? (s/n): ").lower().strip()
        
        if substituir != 's':
            print("Cadastro cancelado.")
            return
    
    next_hop = input("Digite o próximo salto (IP): ").strip()
    interface = input("Digite a interface (ex: eth0): ").strip()
    
    try:
        metrica = int(input("Digite a métrica (número inteiro): "))
    except ValueError:
        print("Erro: Métrica deve ser um número inteiro.")
        return
    
    # Validações básicas
    if not next_hop or not interface:
        print("Erro: Next hop e interface não podem estar vazios.")
        return
    
    if metrica < 0:
        print("Erro: Métrica deve ser um valor não negativo.")
        return
    
    # Armazena a rota como tupla
    tabela_rotas[destino] = (next_hop, interface, metrica)
    print(f"Rota para '{destino}' cadastrada com sucesso.")


def exibir_tabela_completa(tabela_rotas):
    """
    Exibe a tabela de roteamento completa ordenada por métrica.
    """
    if not tabela_rotas:
        print("\nTabela de roteamento vazia.")
        return
    
    print("\nTabela de Roteamento Completa")
    print("=" * 70)
    print(f"{'Destino':<20} {'Next Hop':<15} {'Interface':<12} {'Métrica':<8}")
    print("-" * 70)
    
    # Ordena as rotas pela métrica (terceiro elemento da tupla)
    rotas_ordenadas = sorted(tabela_rotas.items(), key=lambda x: x[1][2])
    
    for destino, (next_hop, interface, metrica) in rotas_ordenadas:
        print(f"{destino:<20} {next_hop:<15} {interface:<12} {metrica:<8}")
    
    print("-" * 70)
    print(f"Total de rotas: {len(tabela_rotas)}")


def buscar_rota_especifica(tabela_rotas):
    """
    Busca e exibe informações de uma rota específica.
    """
    if not tabela_rotas:
        print("\nTabela de roteamento vazia.")
        return
    
    destino = input("\nDigite a rede de destino para buscar: ").strip()
    
    if destino in tabela_rotas:
        rota = tabela_rotas[destino]
        print(f"\nRota encontrada para '{destino}':")
        print(f"Next Hop: {rota[0]}")
        print(f"Interface: {rota[1]}")
        print(f"Métrica: {rota[2]}")
    else:
        print(f"Rota para '{destino}' não encontrada.")


def listar_interfaces_unicas(tabela_rotas):
    """
    Lista todas as interfaces únicas utilizando conjunto (set).
    """
    if not tabela_rotas:
        print("\nTabela de roteamento vazia.")
        return
    
    # Extrai interfaces usando set comprehension
    interfaces_unicas = {rota[1] for rota in tabela_rotas.values()}
    
    print(f"\nInterfaces únicas utilizadas ({len(interfaces_unicas)}):")
    for interface in sorted(interfaces_unicas):
        print(f"- {interface}")


def calcular_media_metricas(tabela_rotas):
    """
    Calcula e exibe a média das métricas de todas as rotas.
    """
    if not tabela_rotas:
        print("\nTabela de roteamento vazia.")
        return
    
    # Extrai todas as métricas (terceiro elemento de cada tupla)
    metricas = [rota[2] for rota in tabela_rotas.values()]
    
    media = sum(metricas) / len(metricas)
    
    print(f"\nEstatísticas das Métricas:")
    print(f"Total de rotas: {len(metricas)}")
    print(f"Métrica mínima: {min(metricas)}")
    print(f"Métrica máxima: {max(metricas)}")
    print(f"Média das métricas: {media:.2f}")


# Execução do programa
if __name__ == "__main__":
    criar_tabela_roteamento()
