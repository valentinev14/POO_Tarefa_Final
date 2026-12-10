# Sistema de Comércio Eletrônico – Tarefa Final de POO (Streamlit)

## Como executar
```
pip install -r requirements.txt
streamlit run index.py
```
Login inicial do administrador: **e-mail `admin` / senha `1234`**.
Os dados ficam em `dados/*.json` e as imagens dos produtos em `imagens/` (criados automaticamente).
`python testes.py` executa os testes da lógica (usa uma pasta temporária).

## Arquitetura em camadas
```
index.py      -> menu lateral e controle de sessão por perfil (visitante, cliente, entregador, admin)
templates/    -> UI: telas Streamlit (só entrada/saída; capturam ValueError e mostram a mensagem)
service.py    -> operações e regras de negócio (lançam ValueError)
models/       -> entidades (validam o próprio estado) + dao.py (persistência JSON e imagens)
```
Classes: `Usuario` (superclasse) -> `Cliente`, `Entregador`; `Categoria`; `Produto` (com `imagem`);
`Venda` (carrinho = venda com situação "Carrinho"); `VendaItem`.

## Requisitos da Tarefa Final
| Item | Onde |
|------|------|
| I – Cadastro de produtos com imagem | `manterprodutoui.py`, `Service.produto_inserir/atualizar` (upload validado: PNG/JPG/GIF/WEBP, até 5 MB) |
| II, III – Imagens em Listar produtos e Carrinho | `listarprodutosui.py`, `visualizarcarrinhoui.py` |
| IV – Minhas compras com itens e imagens | `listarcomprasui.py` |
| V – Abrir conta também para entregador | `abrircontaui.py`, `Service.abrir_conta` |
| VI – Perfil do entregador | `perfilentregadorui.py` |
| VII – Cadastro de entregadores (admin) | `manterentregadorui.py` |
| VIII – Distribuir entrega (Pedido realizado -> enviado -> entregue) | `distribuirentregaui.py`, `Service.entrega_distribuir` |
| IX – Vendas com situação de entrega | `listarvendasui.py` |
| X, XI – Minhas entregas / Confirmar entrega | `minhasentregasui.py`, `Service.entrega_confirmar` |
| XII – Nova funcionalidade (admin) | **Painel de Indicadores**: `painelui.py`, `Service.indicadores` |

## Principais validações (Lista 11)
- Modelo: nome/e-mail/senha vazios, descrição vazia, preço/estoque/quantidade negativos, data de venda no futuro.
- Service: e-mail duplicado (clientes e entregadores compartilham o login), categoria/produto com descrição repetida,
  exclusão de cliente com carrinho/compras, de categoria com produtos, de produto em carrinho/vendido,
  de entregador com entregas, estoque insuficiente na compra, reajuste com percentual zero,
  confirmação de entrega de pedido que não é do entregador ou que não está "enviado".
