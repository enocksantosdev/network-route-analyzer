# Gerenciador de Tabela de Roteamento e Análise de IPs

**Disciplina:** Programação de Redes com Python  
**Professor:** Guidson Coelho de Andrade  
**Curso:** Especialização em Redes de Computadores e Computação Distribuída  
**Autor:** Enock Soares Santos
---

## 🎯 Objetivo
Desenvolver um sistema para gerenciar tabela de roteamento utilizando estruturas de dados Python (`dicionários`, `tuplas`, `conjuntos` e `listas`), simulando o armazenamento e análise de rotas de rede.

---

## ⚙️ Implementação

### 1. Estrutura de Dados
O sistema utiliza um dicionário como estrutura principal:

```python
tabela_rotas = {
    "192.168.1.0/24": ("10.0.0.1", "eth0", 10),
    "10.0.0.0/8": ("192.168.1.1", "eth1", 5)
}
```

- **Chave:** Rede de destino (string)  
- **Valor:** Tupla contendo `(next_hop, interface, métrica)`  

### 2. Funcionalidades Implementadas
- **F1 - Cadastro de Rotas**
  - Coleta de dados: destino, next hop, interface, métrica  
  - Validação de campos obrigatórios  
  - Detecção de duplicatas com opção de substituição  

- **F2 - Exibição da Tabela**
  - Ordenação por métrica crescente usando `sorted()`  
  - Formatação tabular  
  - Contador total de rotas  

- **F3 - Busca Específica**
  - Busca direta por chave no dicionário (O(1))  
  - Exibição formatada dos dados da rota  

- **F4 - Interfaces Únicas**
  - Uso de `set` para eliminar duplicatas  
  - Extração via set comprehension  

- **F5 - Estatísticas de Métricas**
  - Cálculo de média, mínimo e máximo  
  - Uso de lista para extração das métricas  

- **F6 - Menu Interativo**
  - Interface em linha de comando com 6 opções  
  - Loop principal com tratamento de entradas inválidas  

---

## 🖥️ Código Principal (trecho)

```python
def criar_tabela_roteamento():
    tabela_rotas = {}
    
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
            break
        else:
            print("Opcao inválida.")
```

---

## 📊 Estruturas de Dados Utilizadas

| Estrutura  | Aplicação                  | Justificativa |
|------------|-----------------------------|---------------|
| Dicionário | Armazenamento das rotas    | Acesso O(1) por chave (destino) |
| Tupla      | Dados de cada rota         | Estrutura imutável e ordenada |
| Conjunto   | Interfaces únicas          | Eliminação de duplicatas |
| Lista      | Ordenação e estatísticas   | Operações de cálculo e ordenação |

---

## ✅ Validações Implementadas
- Campos obrigatórios não podem estar vazios  
- Métrica deve ser número inteiro não negativo  
- Rotas duplicadas podem ser substituídas  
- Verificação de tabela vazia antes de operações  

---

## 🖱️ Exemplo de Execução

```
Opcoes disponíveis:
1. Cadastrar nova rota
...
Escolha uma opcao (1-6): 1

Digite a rede de destino: 192.168.1.0/24
Digite o próximo salto: 10.0.0.1
Digite a interface: eth0
Digite a métrica: 10
Rota cadastrada com sucesso.

Escolha uma opcao (1-6): 2

Destino              Next Hop        Interface    Métrica
------------------------------------------------------------
192.168.1.0/24       10.0.0.1        eth0         10
```

---

## 📌 Conclusão
O sistema foi implementado com sucesso, atendendo todos os requisitos:

- Cadastro múltiplo de rotas  
- Dicionário com chave=destino e valor=tupla  
- Exibição ordenada por métrica  
- Busca por rede específica  
- Interfaces únicas com `set`  
- Cálculo de média das métricas  
- Tratamento de redes duplicadas  
