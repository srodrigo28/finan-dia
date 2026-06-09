Crie a tela de dashboard principal do projeto FinanDia usando Python Flask no backend e HTML, Tailwind CSS e JavaScript no frontend, mantendo o mesmo padrao visual das telas de login e cadastro ja existentes.

Use como referencia obrigatoria a imagem `3-dashboard.png`.

Todo o desenvolvimento deve seguir a estrutura atual do projeto dentro da pasta `app`, com separacao clara entre frontend e backend:

`app/api`
`app/web`
`app/test`

Objetivo desta etapa:

Construir a tela inicial autenticada da plataforma com visual moderno, tema escuro, componentes reutilizaveis e base pronta para evoluir para as demais areas como movimento, relatorios, tarefas e perfil.

Fluxo de autenticacao esperado:

- Assim que o usuario concluir o cadastro com sucesso, ele deve ser redirecionado automaticamente para a dashboard.
- Assim que o usuario fizer login com sucesso, ele deve ser redirecionado automaticamente para a dashboard.
- A autenticacao deve persistir em sessao para evitar que o usuario precise fazer login repetidamente.
- Se o usuario ja estiver autenticado, acessar `/login` ou `/register` deve redirecionar para a dashboard.
- A dashboard deve ser protegida e exigir autenticacao ativa.

Stack obrigatoria:

- Backend em Python com Flask.
- Frontend com HTML, Tailwind CSS e JavaScript.
- Banco SQLite apenas para estrutura inicial e futuras integracoes.
- Arquitetura MVC simples, organizada e escalavel.

Direcao visual obrigatoria:

- Reproduzir com alta fidelidade o layout da imagem `3-dashboard.png`.
- Usar tema escuro sofisticado com fundo azul-marinho quase preto.
- Aplicar gradientes sutis e profundidade nos cards.
- Bordas finas e discretas com brilho azul suave.
- Hierarquia visual forte no titulo, numeros e destaques financeiros.
- Animacoes leves de entrada, hover e transicao entre estados.
- Interface responsiva para desktop e mobile.

Bibliotecas e recursos obrigatorios:

- Tailwind CSS para base visual.
- Lucide Icons ou biblioteca equivalente para icones consistentes.
- Chart.js para os graficos principais.
- Biblioteca de animacao leve como Motion One, AOS ou animacoes proprias em CSS e JavaScript.
- Toastify mantido para feedback visual caso algum dado falhe ao carregar.

Regras de arquitetura de componentes:

- O menu principal deve ser obrigatoriamente um componente reutilizavel, pois sera usado nas demais telas do sistema.
- Esse componente deve ser preparado para reutilizacao em:
  - Dashboard
  - Movimento
  - Relatorio
  - Tarefas
  - Perfil
- O componente de menu deve aceitar estado ativo para destacar a pagina atual.
- O menu deve funcionar bem no mobile e no desktop.
- Se necessario, criar versao fixa inferior para mobile e estrutura adaptavel para futuras variacoes.

Comportamento esperado do menu componente:

- Exibir icones e rotulos.
- Destacar visualmente o item ativo.
- Ter hover suave.
- Ter estrutura facil de reaproveitar em templates Flask.
- Ser implementado como partial, include ou componente reutilizavel dentro de `app/web/templates/components`.

Elementos obrigatorios da tela:

- Topo com botao de menu hamburguer.
- Titulo principal `Dashboard`.
- Icone de notificacao com indicador visual.
- Saudacao personalizada, por exemplo `Ola, Joao!`.
- Texto de apoio resumindo o estado do negocio.
- Filtro superior de periodo com seletor visual.

Filtros obrigatorios:

- Criar filtro de visualizacao por `Dia`, `Semana` e `Mes`.
- Esse filtro deve existir pelo menos nos cards principais da dashboard.
- Ao trocar o filtro, os dados exibidos devem reagir visualmente.
- Mesmo que os dados sejam mockados nesta fase, a estrutura deve ser preparada para dados reais vindos da API.
- O estado selecionado do filtro deve atualizar:
  - grafico comparativo
  - grafico de distribuicao
  - cards de resumo
  - total movimentado

Secoes obrigatorias da tela:

1. Bloco de cabecalho

- Botao de menu.
- Titulo da pagina.
- Icone de notificacoes.
- Saudacao do usuario.
- Subtitulo com resumo do dia.
- Seletor de data ou periodo no topo, com visual parecido com a referencia.

2. Card `Comparativo do Periodo`

- Titulo e subtitulo explicativo.
- Filtro local com seletor `Dia`, `Semana` e `Mes`.
- Grafico de linhas com pelo menos quatro categorias:
  - Orcamentos
  - Aguardando
  - Aprovados
  - Clientes
- Legenda visual com cores coerentes com a referencia.
- Eixo horizontal com marcacoes de horario ou periodo.
- Animacao suave ao renderizar ou trocar o filtro.

3. Cards de resumo logo abaixo do grafico

- Criar cards menores com icone, numero principal, rotulo e comparativo percentual.
- Cards obrigatorios:
  - Orcamentos
  - Aguardando
  - Aprovados
  - Clientes
- Cada card deve ter:
  - icone relacionado
  - numero em destaque
  - nome da metrica
  - percentual com seta ou indicacao positiva
- Os cards devem responder ao filtro selecionado.

4. Card `Distribuicao do Periodo`

- Titulo e subtitulo.
- Filtro local com `Dia`, `Semana` e `Mes`.
- Grafico de rosca ou doughnut usando Chart.js.
- Legenda lateral com nome, quantidade e percentual.
- Cores consistentes com o grafico comparativo.
- Animacao suave ao trocar o filtro.

5. Card de resumo financeiro

- Bloco com icone financeiro.
- Texto `Total movimentado`.
- Valor principal em destaque, como `R$ 5.650,00`.
- Comparativo percentual abaixo.
- Botao de acao `Ver relatorio completo`.
- Visual forte, limpo e alinhado ao restante da tela.

6. Navegacao inferior

- Implementar menu inferior com os itens:
  - Dashboard
  - Movimento
  - Relatorio
  - Tarefas
  - Perfil
- O item `Dashboard` deve iniciar como ativo.
- Esse menu deve ser o mesmo componente reutilizavel mencionado acima.

Dados mockados esperados:

- Criar estrutura JavaScript ou endpoint Flask que forneca dados mockados para:
  - dia
  - semana
  - mes
- Os dados devem alterar valores de cards e graficos.
- Organizar os mocks de forma clara para futura substituicao por dados reais da API.

Requisitos tecnicos:

- Criar rota Flask para renderizar a dashboard.
- Criar endpoint inicial da API para fornecer dados mockados do dashboard.
- Separar controller, service e model quando fizer sentido.
- Preparar o frontend para consumir os dados da API via JavaScript.
- Evitar codigo duplicado entre login, cadastro e dashboard.
- Reaproveitar a base visual ja criada sempre que possivel.

Organizacao recomendada:

- `app/web/templates/dashboard.html`
- `app/web/templates/components/menu.html`
- `app/web/static/js/dashboard.js`
- `app/api/controllers/dashboard_controller.py`
- `app/api/services/dashboard_service.py`

Boas praticas esperadas:

- Codigo limpo e legivel.
- Estrutura escalavel para proximas telas.
- Componentes reutilizaveis.
- Nomes de arquivos e variaveis claros.
- Comentarios curtos apenas quando ajudarem de verdade.
- Responsividade bem resolvida.

Prioridades de implementacao:

- Fidelidade visual a `3-dashboard.png`.
- Menu como componente reutilizavel.
- Filtro funcional de `Dia`, `Semana` e `Mes`.
- Graficos bonitos e consistentes.
- Base pronta para crescimento do produto.

Antes de comecar a codificar:

- Apresente a estrutura dos arquivos novos.
- Explique como o componente de menu sera reutilizado nas outras paginas.
- Depois implemente a tela completa da dashboard.
