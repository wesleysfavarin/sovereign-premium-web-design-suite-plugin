# SOVEREIGN Premium Web Design Suite

**Seis plugins para projetar, animar e revisar interfaces.** A suíte lê o briefing em português ou inglês e sugere quais dos cinco módulos usar. Um painel de estoque e uma página de áudio interativa pedem decisões diferentes. Os dois exemplos estão aqui para você testar.

[Instalação](docs/INSTALACAO.md) · [Tutorial para vídeo](docs/TUTORIAL.md) · [English](docs/EN.md) · [Créditos e licenças](THIRD_PARTY.md)

[![Maré, paisagem Dunas com um sol laranja e linhas topográficas em movimento](docs/images/dunas.jpg)](demo/Mare-previa.mp4)

## Experimente em um minuto

Baixe o repositório em **Code → Download ZIP**, extraia a pasta e abra [demo/Mare.html](demo/Mare.html) no navegador. No GitHub, o link do HTML mostra o arquivo. Para interagir, abra a cópia baixada. Não precisa de servidor, cartão, chave ou cadastro para essa demonstração.

Clique em **Ouvir**, ajuste a intensidade e use ← e → para navegar. A página sintetiza o áudio localmente e respeita a preferência por movimento reduzido.

| Bruma | Maré alta |
|---|---|
| ![Bruma, montanhas escuras e sol lilás](docs/images/bruma.jpg) | ![Maré alta, ondas e sol verde](docs/images/mare-alta.jpg) |

[Vídeo de 9 segundos, sem som](demo/Mare-previa.mp4) · [Código do site](demo/site/) · [Briefing](demo/BRIEF.md) · [Direção visual](demo/DESIGN.md)

## Veja a seleção automática

Com Git e Python 3.10 ou superior, execute no terminal.

```bash
git clone https://github.com/wesleysfavarin/sovereign-premium-web-design-suite-plugin.git
cd sovereign-premium-web-design-suite-plugin
python3 scripts/suite.py demo/BRIEF.md
python3 scripts/suite.py demo/DASHBOARD.md
```

O primeiro comando de seleção encontra os cinco módulos. O segundo escolhe UI/UX Pro Max e Impeccable. O modo padrão apenas lê os arquivos e exibe o plano em JSON. A criação do site é conduzida pelo agente com o briefing, os guias, o código e os testes. Consulte [como instalar e executar a suíte](docs/INSTALACAO.md).

## Escolha o módulo certo

| Plugin | Quando usar |
|---|---|
| [SOVEREIGN Premium Web Design Suite](plugins/premium-web-design-suite/) | Selecionar os módulos, verificar os recursos conhecidos e coordenar as verificações locais |
| [MotionSites AI](plugins/motionsites-ai/) | Compor uma landing page e comparar renderizações de desktop e celular |
| [UI/UX Pro Max](plugins/ui-ux-pro-max/) | Escolher tipografia, cores, componentes e diretrizes por tecnologia |
| [AI UI/UX Motion Engine](plugins/ai-ui-ux-motion-engine/) | Planejar cenas, preparar vídeo para rolagem e conferir os quadros |
| [Impeccable](plugins/impeccable/) | Revisar hierarquia, legibilidade, acessibilidade e acabamento |
| [Brief2Motion](plugins/brief2motion/) | Selecionar padrões, implementar interações e testar o comportamento no navegador |

## Exemplo para o agente

> Use $premium-web-design-suite para criar uma landing page em português para um estúdio de música. Use uma única interação central, preserve uma versão sem movimento e valide o teclado em desktop e celular. Entregue o código e os resultados observados. Mantenha o projeto local.

No ChatGPT Work, quando o cliente disponibilizar a skill instalada, selecione-a com @. A disponibilidade de catálogos locais depende do cliente e das permissões da conta. Baixar o repositório não altera automaticamente sua conta.

## Testes

```bash
python3 -B -m unittest discover -s tests -v
```

Os testes básicos usam a biblioteca padrão do Python. Confira [os testes de navegador e os limites das medições](docs/QUALIDADE.md).

## Autoria

Curadoria, adaptações, orquestração e demonstração por [Wesley Favarin](https://github.com/wesleysfavarin). Os cinco projetos de origem conservam suas autorias e licenças. Este catálogo é independente e não implica endosso dos mantenedores ou da OpenAI.

O código da suíte tem [licença MIT](LICENSE). Consulte as [condições de cada componente e recurso](THIRD_PARTY.md) antes de reutilizar ou redistribuir.
