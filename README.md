# Sistema Bancário em Python com POO

Projeto desenvolvido para o desafio **Modelando o Sistema Bancário em POO com Python**, da DIO. O sistema roda no terminal e permite cadastrar clientes, criar contas e registrar movimentações.

## Funcionalidades

- Cadastro de clientes sem CPF duplicado.
- Criação e listagem de contas correntes. Se o cliente tiver mais de uma, o menu permite escolher qual usar.
- Depósitos, saques e extrato com data, tipo e valor de cada operação aceita.
- Limites padrão de R$ 500 por saque e três saques por conta durante a execução.
- Avisos coloridos e tratamento de valores inválidos sem fechar o programa.

## Como executar

Com o Python 3 instalado, abra o terminal na pasta do projeto e rode:

```bash
python main.py
```

Não é preciso instalar bibliotecas externas. Para testar, crie um cliente com dados fictícios, abra uma conta, deposite R$ 100 e saque R$ 30. O extrato deve mostrar saldo de **R$ 70,00**. Os dados ficam em memória e são apagados quando o programa fecha.

## O que mudou na versão POO

Na [versão anterior, feita com funções](https://github.com/Gabriel-smota/desafio-sistema-bancario-python), o saldo e o extrato ficavam no programa principal. Agora cada conta tem seu próprio saldo e histórico.

| Arquivo | Responsabilidade |
| --- | --- |
| `main.py` | Menu e interação com o usuário |
| `cliente.py` e `pessoa_fisica.py` | Dados do cliente, contas vinculadas e execução de transações |
| `conta.py` e `conta_corrente.py` | Saldo, operações bancárias e limites de saque |
| `transacao.py`, `deposito.py` e `saque.py` | Contrato e implementação das transações |
| `historico.py` | Registro das operações aceitas |

## Referência

[Trilha Python da DIO](https://github.com/digitalinnovationone/trilha-python-dio)
