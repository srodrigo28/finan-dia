Crie a primeira etapa de um projeto web com Python Flask, focado inicialmente na tela de login.

Todo o projeto deve ficar dentro da pasta `app`, com organizacao clara entre frontend, backend e testes.

Estrutura base esperada:

`app/api`
`app/web`
`app/test`

Stack obrigatoria:

- Backend em Python com Flask.
- Banco de dados SQLite nesta primeira fase.
- Frontend com HTML, Tailwind CSS e JavaScript.
- Arquitetura MVC simples, organizada e escalavel.

Direcao visual obrigatoria para a tela de login:

- Usar como referencia o visual da imagem `login.png`.
- Criar uma interface moderna com tema escuro, sofisticada e responsiva.
- Fundo com gradientes escuros e detalhes sutis em azul.
- Card central com cantos arredondados, efeito de profundidade e borda suave.
- Destaques visuais em azul eletrico para botoes, icones, foco e links principais.
- Tipografia forte no titulo principal e textos secundarios com bom contraste.
- Efeitos visuais sutis, como animacoes de entrada, hover, transicoes e foco nos campos.

Elementos esperados na tela:

- Logo ou icone no topo do card.
- Titulo de boas-vindas.
- Subtitulo curto explicando a proposta da plataforma.
- Alternancia visual entre `Login` e `Criar conta`, mesmo que apenas `Login` esteja funcional nesta fase.
- Campo de e-mail com icone.
- Campo de senha com icone.
- Botao para mostrar ou ocultar senha.
- Opcao `Lembrar de mim`.
- Link `Esqueceu a senha?`.
- Botao principal de entrar com forte destaque visual.
- Area secundaria para login social futuro, como `Google em breve`.

Requisitos funcionais:

- Implementar validacao de formulario no frontend e backend.
- Validar campos obrigatorios.
- Validar formato de e-mail.
- Exibir mensagens de erro e sucesso com biblioteca estilo Toastify.
- Escolher uma biblioteca de icones adequada ao layout.

Objetivo desta etapa:

Desenvolver apenas a tela de login e a base estrutural do projeto, deixando tudo preparado para evoluir depois para cadastro, autenticacao completa e demais modulos.

Entregas desta fase:

- Estrutura inicial do projeto organizada dentro de `app`.
- Separacao clara entre `app/api` e `app/web`.
- Rota Flask para renderizar a pagina de login.
- Endpoint inicial da API para receber login.
- View da tela inspirada fielmente em `login.png`.
- HTML, CSS utilitario com Tailwind e JavaScript organizados.
- Separacao entre camadas de view, controller e model de forma simples e escalavel.

Boas praticas esperadas:

- Codigo limpo e organizado.
- Estrutura preparada para crescimento do projeto.
- Componentes reutilizaveis quando fizer sentido.
- Nomes de arquivos e pastas claros.
- Comentarios curtos apenas quando realmente ajudarem.

Se precisar tomar decisoes de implementacao, priorize:

- Fidelidade visual ao layout da imagem.
- Simplicidade.
- Escalabilidade.
- Boa experiencia visual.
- Facilidade de manutencao.

Antes de comecar a codificar:

- Apresente rapidamente a estrutura de pastas sugerida dentro de `app`.
- Explique como sera dividida a responsabilidade entre `app/api` e `app/web`.
- Depois inicie a implementacao da tela de login.
