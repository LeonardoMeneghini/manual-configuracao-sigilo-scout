# Manual de configuração e níveis de sigilo do Scout

**Versão:** 15/12/2026  
**Finalidade:** orientar o uso do Scout (Muse) com materiais comuns, confidenciais e sigilosos, reduzindo exposição indevida de dados pessoais, dados de saúde, processos judiciais ou administrativos confidenciais e atas de reuniões reservadas.

> **Regra central:** apagar depois ajuda, mas não transforma a conversa em ambiente sigiloso. Para sigilo de verdade, a proteção tem que existir **antes** do envio.

> **Recomendação essencial:** Mas esta sessão não é criptografada de ponta a ponta. Numa Secure VM, as interações podem ser registradas e revisadas pela Meta para segurança, depuração e melhoria do produto, e as conversas podem contribuir para o desenvolvimento da IA, salvo se você desativar isso em Configurações > Controles de dados. Apagar o arquivo depois não apaga necessariamente esses registros da plataforma.

---

## 1. Como esta sessão trata os dados

- Esta sessão roda em uma **Secure VM** e **não é criptografada de ponta a ponta**.
- Interações e ações podem ser **registradas e revisadas pela Meta** para segurança, depuração e melhoria do produto.
- Conversas podem contribuir para o desenvolvimento da IA da Meta, salvo desativação em **Configurações > Controles de dados**.
- O Scout consegue apagar arquivos, cópias de trabalho, textos extraídos, documentos gerados e registros de memória sob seu controle no espaço de trabalho.
- Apagar arquivos **não garante** a eliminação de registros da plataforma, histórico da conversa ou logs fora do controle do Scout.
- Para apagar histórico e arquivos de forma ampla, use **Configurações > Controles de dados > Redefinir**, ciente de que isso apaga histórico, arquivos e tarefas ativas.

### Políticas e fontes oficiais (complementares)

- [Política de Privacidade do Muse](https://muse.ai/privacy)
- [Termos de Serviço do Muse](https://muse.ai/terms)
- [Política de Privacidade da Meta](https://www.facebook.com/privacy/policy)
- [Termos de Serviço da Meta AI](https://www.facebook.com/legal/ai-terms)
- [Central de Privacidade — IA generativa](https://www.facebook.com/privacy/genai)
- [Política de Saúde da Meta](https://www.facebook.com/privacy/policies/health/)

As políticas oficiais prevalecem sobre este manual.

---

## 2. Níveis de sigilo

### Nível 1 — Verde: material comum ou público

**Exemplos:** textos públicos, artigos publicados, material de aula, documentos sem dados pessoais, tarefas administrativas comuns.

**Pode fazer:**
- Enviar o material completo.
- Pedir análise, resumo, edição e geração de arquivos.
- Manter arquivos e memória para continuidade, se útil.

**Cuidados mínimos:**
- Não incluir senhas, chaves, códigos ou dados bancários no chat.
- Confirmar a finalidade quando houver qualquer dado pessoal.

### Nível 2 — Amarelo: confidencial com autorização clara

**Exemplos:** manuscrito em revisão com autorização da revista/autores, documento interno não sigiloso, contrato ou relatório confidencial cuja política institucional permita uso de IA externa, dados pessoais estritamente necessários.

**Antes de enviar:**
1. Confirmar **autorização** e compatibilidade com a política da instituição.
2. **Anonimizar**: remover nomes, CPF, RG, e-mail, telefone, endereço, nº de processo/ficha/prontuário, assinaturas e identificadores indiretos.
3. Enviar **só os trechos necessários**, não o dossiê completo.
4. Desativar o uso para treinamento em **Configurações > Controles de dados**, quando aplicável.
5. Combinar explicitamente: finalidade, o que pode ser aberto/inspecionado, o que não deve ser salvo em memória e o que deve ser apagado ao final.

**Durante:**
- O Scout não deve buscar informações externas sobre pessoas ou documentos sem autorização específica.
- Não repetir identificadores desnecessários nas respostas.
- Não compartilhar com terceiros nem publicar links sem autorização expressa.

**Depois:**
- Apagar arquivo original, extrações, rascunhos e derivados sob controle do Scout.
- Não registrar conteúdo confidencial em memória de longo prazo; registrar, no máximo, a preferência/procedimento.
- Confirmar ao usuário o que foi apagado e o que não está sob controle do Scout.

### Nível 3 — Vermelho: sigilo estrito

**Exemplos:** processo sob segredo de justiça, processo administrativo sigiloso, ata de reunião reservada, dado de saúde identificável, prontuário, exame médico real, informação sob dever profissional de sigilo, credenciais e segredos.

**Regra:** **não enviar conteúdo identificável** para esta conversa.

**Alternativas seguras:**
- Ferramenta aprovada pela instituição/órgão.
- Processamento local, no equipamento autorizado.
- Versão **anonimizada ou sintética**, só com a estrutura do problema e dados fictícios.
- Perguntas genéricas de método, sem fatos identificáveis do caso.
- Modelo fictício marcado como **“TESTE — SEM VALIDADE”**, quando a finalidade for auditoria/treinamento.

**Importante:** se a divulgação externa já é proibida, apagar depois não desfaz a divulgação. A autorização e a norma aplicável decidem antes do envio.

---

## 3. Regra específica de LGPD adotada pelo Leonardo

Registrada em 15/12/2026:

- Não abrir, inspecionar nem verificar autenticidade de documentos de saúde ou outros documentos pessoais sensíveis **sem autorização explícita para essa finalidade específica**.
- Enviar um arquivo **não** autoriza inspeção além do combinado.
- Na dúvida, **perguntar antes de abrir**.
- Se um documento sensível for enviado por engano: não ler além do mínimo, não repetir identificadores, oferecer apagar imediatamente e apagar se ele pedir.

---

## 4. Checklist antes de enviar qualquer material sensível

- [ ] Qual é o nível: verde, amarelo ou vermelho?
- [ ] Tenho autorização para usar IA externa com este material?
- [ ] A política da instituição/órgão permite?
- [ ] Removi identificadores diretos e indiretos?
- [ ] Estou enviando só o trecho necessário?
- [ ] Desativei o uso para treinamento, se aplicável?
- [ ] Combinei finalidade, limites de inspeção, memória e apagamento?
- [ ] Há alternativa local ou aprovada que seja mais segura?

Se qualquer resposta do nível vermelho for “não sei”, trate como vermelho até esclarecer.

---

## 5. Frases prontas para configurar o Scout

Use no início da tarefa:

> “Nível amarelo. Você está autorizado a abrir somente este arquivo para [finalidade]. Não busque informações externas, não salve conteúdo em memória, não repita identificadores e apague o arquivo e os derivados ao final.”

> “Nível vermelho. Não vou enviar o documento. Vou descrever uma versão anonimizada/sintética e quero só ajuda de método.”

> “Não abra este arquivo ainda. Primeiro me diga o que você precisaria verificar e aguarde minha autorização.”

> “Apague o arquivo e todos os derivados sob seu controle e confirme o que foi removido.”

---

## 6. Se algo sensível for enviado por engano

1. Parar a tarefa.
2. Não abrir/inspecionar além do mínimo já inevitável.
3. Não repetir identificadores.
4. Apagar arquivo e derivados sob controle do Scout, se o usuário pedir.
5. Explicar o limite: histórico/logs da plataforma não são apagados pelo Scout no chat; o usuário pode usar **Configurações > Controles de dados**.
6. Registrar a regra/preferência para não repetir, sem registrar o conteúdo sensível.

---

## 7. Resumo de decisão

| Situação | Decisão |
|---|---|
| Público/comum | Enviar e trabalhar normalmente |
| Confidencial com autorização | Anonimizar, minimizar, combinar limites, apagar depois |
| Sigilo estrito/dado de saúde identificável | Não enviar; usar alternativa aprovada, local, anonimizada ou sintética |
| Dúvida sobre autorização | Perguntar antes de abrir/enviar |
| Enviado por engano | Parar, não inspecionar, apagar sob controle e orientar sobre controles da plataforma |
