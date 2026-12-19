# Demonstração do KRISKO AI Assistant

## Preparação

Em um ambiente local novo, execute `docker compose up --build -d`. Aguarde o endpoint http://localhost:8000/ready retornar HTTP 200. Abra http://localhost:3000.

## Roteiro de apresentação (3 minutos)

1. Clique em **Carregar exemplo** para preencher um documento sintético e uma pergunta.
2. Clique em **Adicionar e indexar**. Aguarde a confirmação de indexação.
3. Envie a pergunta sobre o prazo de entrega. A resposta esperada menciona 3 a 5 dias úteis.
4. Expanda a fonte citada e mostre o trecho recuperado e a similaridade.
5. Pergunte algo não contido no documento, como o número do passaporte do diretor. O comportamento esperado é a abstenção sem fontes.
6. Explique a arquitetura RAG, o armazenamento vetorial e a validação de citações. Mostre os resultados do benchmark no README.

## Capturas para o portfólio

Registre a interface inicial, a resposta fundamentada com fonte expandida e a resposta sem evidência. Utilize somente dados fictícios. Não apresente imagens simuladas como capturas reais.

## Critérios de aceite antes da release

- [ ] CI e benchmark aprovados no código candidato à release.
- [ ] Interface aberta em navegador e fluxo acima executado manualmente.
- [ ] Capturas reais revisadas, sem dados sensíveis.
- [ ] Limitações de idioma, segurança e escopo documentadas.
- [ ] Revisão e aprovação do pull request antes do merge.
- [ ] Tag e release publicadas após o merge aprovado.

O roteiro descreve comportamentos esperados, não uma execução manual já comprovada. O benchmark automatizado não substitui a validação visual.
