# Simulador do Protocolo de Manchester

Projeto desenvolvido em Python para simular a triagem de pacientes baseada no **Protocolo de Manchester**, utilizando **árvore de decisão** e **filas FIFO**.

---

## Como executar

```bash
python simulador.py
```

Funcionalidades:

1️ - Cadastrar paciente → faz perguntas da triagem e coloca o paciente na fila da cor correspondente.
2️ - Chamar paciente → remove o próximo paciente da fila mais urgente disponível.
3️ - Mostrar status → exibe quantos pacientes há em cada fila.
0️ - Sair → encerra o programa.

Classificações:

Vermelho — Emergência (atendimento imediato)

Laranja — Muito urgente

Amarelo — Urgente

Verde — Pouco urgente

Azul — Não urgente

Estrutura usada:

Classe NodoArvore → representa uma pergunta ou uma cor final

Classe Fila → gerencia pacientes em ordem FIFO

Funções principais:

montar_arvore() → cria a árvore de decisão

triagem(arvore) → percorre a árvore com perguntas

main() → controla o menu principal

Exemplo de uso:
=== SISTEMA DE TRIAGEM MANCHESTER ===
1 - Cadastrar paciente
2 - Chamar paciente
3 - Mostrar status das filas
0 - Sair
Escolha: 1

Nome do paciente: João
O paciente está respirando? (s/n): s
Está com dor intensa? (s/n): s
Cor atribuída: Laranja - Muito urgente
Paciente João adicionado à fila laranja.

=== SISTEMA DE TRIAGEM MANCHESTER ===
1 - Cadastrar paciente
2 - Chamar paciente
3 - Mostrar status das filas
0 - Sair
Escolha: 2

Chamando paciente da fila Laranja: João

Requisitos:

Python 3.8 ou superior

Executar o script no terminal ou no VS Code
