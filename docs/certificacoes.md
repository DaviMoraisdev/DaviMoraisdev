# Roadmap de Certificações — 2026 a 2028

**Aluno:** Davi (@DaviMoraisdev) · **Atualizado em:** 02/12/2026 · **Prazo pessoal:** fim de 2028
**Plano detalhado do próximo ciclo:** `plano-certificacoes-dez-2026-abr-2027.md`

## 1. As certificações por nível

| # | Certificação | Nível | Formato | Situação |
|---|---|---|---|---|
| 1 | LPI Linux Essentials | 1 — Fundamentos | Múltipla escolha, conceitual | **Aprovado em 30/11/2026 (780 de 800)** |
| 2 | AWS Cloud Practitioner | 1 — Fundamentos | Múltipla escolha, conceitual | Janeiro de 2027 |
| 3 | GitHub Foundations | 1 — Fundamentos | Múltipla escolha, conceitual | Dezembro de 2026 |
| 4 | AWS AI Practitioner | 1 — Fundamentos | Múltipla escolha, conceitual | Maio de 2027 |
| 5 | HashiCorp Terraform Associate | 2 — Intermediário | Múltipla escolha, técnica | Longo prazo: 2028 |
| 6 | Docker Certified Associate | 2 — Intermediário | Múltipla escolha, técnica | Opcional |
| 7 | LPIC-1 (101 e 102) | 2 — Intermediário | Duas provas, muitos comandos e opções | Março e abril de 2027 |
| 8 | AWS Developer Associate | 2 — Intermediário | Múltipla escolha, técnica | 2º semestre de 2027 |
| 9 | AWS Solutions Architect Associate | 2 — Intermediário | Cenários longos, muitos serviços para comparar | 1º trimestre de 2028 |
| 10 | AWS Machine Learning Engineer Associate | 3 — Avançado | Múltipla escolha, com base de ML e dados de fora da trilha principal | Depois de 2028 |
| 11 | LFCS | 3 — Avançado | Prática no terminal | Opcional |
| 12 | Red Hat RHCSA (EX200) | 3 — Avançado | Prática, cerca de 3 horas, sem internet | 2º semestre de 2027 |
| 13 | CKA | 3 — Avançado | Prática de Kubernetes, tempo apertado | Longo prazo: fim de 2028 |
| 14 | Red Hat RHCE | 3 — Avançado | Prática, exige o RHCSA, automação com Ansible | 2028 |

A numeração segue o nível de dificuldade, não a ordem de estudo. A ordem de estudo está na seção 2.

---

## 2. Linha do tempo

Mesma carga de referência do Linux Essentials e do ciclo atual: cerca de 10 horas por semana, ao lado do ADS.

### 2026 e 2027

| Período | Certificação | Nível | Por que neste ponto |
|---|---|---|---|
| Dez/2026 | **GitHub Foundations** | 1 | Ganho rápido: aproveita o uso diário de Git e GitHub |
| Jan/2027 | **AWS Cloud Practitioner** | 1 | Primeira AWS e porta da trilha; depois dela, as próximas provas da AWS saem com 50% de desconto |
| Fev a mar/2027 | **LPIC-1 101** | 2 | Continuação natural do Linux Essentials, com o conteúdo ainda fresco |
| Mar a abr/2027 | **LPIC-1 102** | 2 | Em sequência com a 101: o certificado só existe com as duas |
| Mai/2027 | **AWS AI Practitioner** | 1 | Prova leve depois do LPIC-1, com o desconto da AWS e a base do Cloud Practitioner ainda fresca |
| Jun a ago/2027 | **AWS Developer Associate** | 2 | A mais alinhada ao seu trabalho de back-end (Lambda, API Gateway, DynamoDB, SDK, CI/CD). Aprovada, ela também renova o Cloud Practitioner |
| Set a dez/2027 | **RHCSA** | 3 | Primeira prova prática. Chega depois do LPIC-1, com a VM Rocky Linux já montada |

### 2028

| Período | Certificação | Nível | Por que neste ponto |
|---|---|---|---|
| Jan a mar/2028 | **AWS Solutions Architect Associate** | 2 | Depois do Developer Associate, que já cobre boa parte dos serviços dela |
| Abr a mai/2028 | **Terraform Associate** | 2 | Infraestrutura como código aplicada à AWS que você já conhece |
| Jun a set/2028 | **RHCE** | 3 | Exige o RHCSA; Ansible fecha a trilha Red Hat |
| Out a dez/2028 | **CKA** ou **AWS ML Engineer Associate** | 3 | Uma vaga para escolher em 2028, conforme o rumo da carreira: Kubernetes e plataforma, ou dados e ML |

**Resultado em dezembro de 2028:** 11 certificações, contando o Linux Essentials, se a linha do tempo se mantiver. Ficam para depois de 2028 a outra opção da última vaga (CKA ou ML Engineer) e as duas opcionais.

---

## 3. As opcionais

| Certificação | Recomendação | Motivo |
|---|---|---|
| **LFCS** | Pular, salvo se aparecer exigência de mercado | Prova prática que cobre quase o mesmo terreno do RHCSA e do LPIC-1. Com os dois, acrescenta pouco ao currículo |
| **Docker Certified Associate** | Só se sobrar espaço | A Mirantis ainda oferece a prova, mas o guia público usa termos do antigo Docker Enterprise, a validade é de 2 anos e a CKA cobre contêineres com mais peso no mercado. Se entrar, o melhor encaixe é logo antes da CKA |

---

## 4. Validade e renovação

| Certificação | Validade | Como renova |
|---|---|---|
| Linux Essentials | Vitalícia | — |
| GitHub Foundations | Sem expiração | — |
| LPIC-1 | 5 anos | Nova prova ou certificação LPI de nível superior |
| AWS (todas) | 3 anos | Uma Associate aprovada renova a Cloud Practitioner; a ML Engineer Associate renova a AI Practitioner |

Por isso a ordem das AWS importa: com o Developer Associate em 2027 e o Solutions Architect em 2028, as fundamentais se mantêm válidas sem prova extra.

---

## 5. Riscos do roadmap

| Risco | Mitigação |
|---|---|
| **Orçamento.** As Associate da AWS, as Red Hat e a CKA custam bem mais que as fundamentais | Uma prova por bloco, comprada no começo dele; o desconto de 50% da AWS em toda prova depois da primeira; promoções conferidas antes de cada compra |
| **Semestres do ADS** | Cada bloco tem uma semana de folga; se um bloco escorregar, a data seguinte anda junto e o plano registra a nova data |
| **Provas práticas (RHCSA, RHCE, CKA)** | Não se preparam com simulado de múltipla escolha: exigem laboratório cronometrado. O método V do Linux Essentials é a base |
| **Rotina de onze provas em dois anos** | Pausas planejadas no fim de cada ano e depois de cada prova de nível 3 |

---

## Fontes

- [AWS — Certified Cloud Practitioner](https://aws.amazon.com/certification/certified-cloud-practitioner/)
- [AWS — Certified AI Practitioner](https://aws.amazon.com/certification/certified-ai-practitioner/)
- [Mirantis — Docker Certified Associate](https://training.mirantis.com/certification/dca-certification-exam/)
- [LPI — LPIC-1 Overview](https://www.lpi.org/our-certifications/lpic-1-overview/)