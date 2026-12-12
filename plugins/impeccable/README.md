# Impeccable

Use para auditar, criticar, redesenhar ou polir interfaces web e apps, extrair tokens, revisar UX writing, hierarquia, acessibilidade e performance ou corrigir padrões visuais repetitivos.

Autoria de origem — Paul Bakaus. Versão 4.13.8. https://github.com/pbakaus/impeccable/tree/246123e2cff965b81ae1faafcacd793fb3fea470

Adaptação independente para o catálogo público SOVEREIGN. Inclui manifesto Agent Plugins, compatibilidade Codex e uma entrada de skill com recursos locais. Não implica endosso dos autores. Não ativa hooks nem servidor MCP. Os repositórios de desenvolvimento e seus instaladores não integram o runtime.

## Uso

Adicione esta pasta a um catálogo local conforme https://developers.openai.com/plugins/build/plugins e selecione o plugin no aplicativo compatível. Se a skill estiver instalada no Work, invoque @impeccable. No Codex, use $impeccable. Exemplo em português — Revise hierarquia, acessibilidade e acabamento da interface.

Python 3.10+ e motor 0.1.42 opcional. Após revisar os hashes, execute python3 scripts/engine.py --fetch dentro da skill. O motor é separado, com cache por versão. Inicializadores substituídos e caminhos de referência ajustados. Sem telemetria no adaptador.

Leia skills/impeccable/SKILL.md para os fluxos e caminhos. Os caminhos de scripts são relativos à skill. Use um diretório de projeto limpo. Audite dependências antes de executá-las. Não forneça chaves. A entrega e o uso não incluem serviços comerciais, publicação nem implantação. A autorização para uma mídia não se estende a outras. Respeite as licenças incluídas.
