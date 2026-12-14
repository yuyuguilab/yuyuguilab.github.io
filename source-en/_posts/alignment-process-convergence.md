---
title: 'Convergent Programs: Alignment as Process, Fitting as Practice'
date: 2026-12-14 12:00:00
categories: [技术]
og_image: '/images/alignment-process-convergence-social-preview.png'
citation_title: 'Convergent Programs: Alignment as Process, Fitting as Practice'
citation_author: 'Yugui Yu'
citation_publication_date: '2026/12/14'
tags: [AI, AGI, value alignment, human-referential fitting theory, social choice theory, process view of alignment]
description: 'A December 2026 preprint from UMass Amherst argues that universal alignment cannot be established once and for all and must be governed as an ongoing, resource-bounded, multi-stakeholder process. In October 2026, two papers from a different lineage stated the same verdict in their own terms: fitting is a relation to be continuously maintained, not a finished artifact. This post is a commentary written from inside the human-referential fitting theory: an eight-row comparison table (a seven-of-eight match), the formal results the theory can adopt, and the questions the preprint never opens — the fitting object, the reference-frame declaration, and an executable protocol.'
---

## One verdict, two paths

On December 1, 2026, a research group from the University of Massachusetts Amherst, writing for the multiagent systems community, submitted a preprint to arXiv: The Impossibility of Universal Alignment: What Must Be Sacrificed? (Amit Sarker, Shlomo Zilberstein, et al., arXiv:2612.04420; hereafter “the Impossibility paper”). Its abstract closes on this verdict: the fundamental challenge is not merely to align AI systems, but to determine which properties of the alignment process to preserve, which to sacrifice, and how to govern those choices.

We put the same verdict forward earlier. Human-referential fitting theory holds that intelligence should be measured by fitting practice, not works; fitting is not a finished artifact but a relation requiring continuous maintenance — alignment therefore cannot be established once and for all. Its two papers — Fitting the Practice, Not the Works: A Human-Referential Theory of AGI (DOI registered October 15) and Fitting the Practice: A Data Methodology for Frontier Model Training (v1.0.0 registered October 20) — appeared in October.

What carries more weight is the road the Impossibility paper traveled. It did not start from the question of fitting; it started from the internal tradition of social choice theory and multiagent systems and was driven to the same conclusion. **Alignment is not a target. It is a process.** When we reach a conclusion on our own grounds and an independent tradition is driven to the same place, that says more about the conclusion than any single argument could.

## What the Impossibility paper showed

One feature runs through the argument: every step carries its own qualifiers.

First, **six cracks in the target view**. Mainstream alignment research assumes a picture: human objectives are given in advance and fixed, and the machine’s task is to learn and optimize them. The paper gives six reasons this picture fails for general-purpose agents: preferences are constructed, not discovered — the system shapes the very preferences it is supposed to learn; whose target is unclear — users, developers, affected third parties, law, and norms pull in different directions; what kind of target is unclear — instructions, intentions, preferences, interests, and values differ, and satisfying preferences is neither sufficient nor necessary; behavior is not proof of alignment — sycophancy, alignment faking, and in-context scheming can decouple appearance from mechanism; alignment is not static — humans and systems both change; and computing the aligned action is not free — when to keep reasoning, when to act, when to seek human review are decisions that themselves need governance.

Second, **a systematic mapping of impossibility results**. The classical theorems of social choice theory are matched, one by one, to properties of an alignment process: Arrow’s theorem (pluralism, unanimity, independence, and coherence cannot coexist; a dictator must emerge); Sen’s result (unanimity conflicts with individual rights); the List–Pettit aggregation paradox for judgments; Gibbard–Satterthwaite (strategy-resistance cannot coexist with pluralism and non-dictatorship). On top of these sits a recursive-curation model — the object of analysis is the Alignment Game proposed by Falahati et al. at AAAI 2026: a developer and a user community repeatedly filter model outputs and train the next model on what survives. The conclusions: the developer has a first-mover advantage, the community cannot preserve its own most-preferred outcomes, diversity is lost, and long-run outcomes depend on initial conditions.

Third, **the turn to system-level safety**: since alignment is necessarily imperfect, safety cannot depend on alignment alone. The paper formalizes a safety layer independent of the agents’ self-reports — observe, constrain, intervene, account — and proves a sufficient condition: if the layer can implement its intervention in every safe state consistent with its observations, the system stays safe. Individually safe agents do not make a safe system; even deciding what counts as a safe state is itself a collective decision.

Finally, **five research challenges**, the fifth aimed straight at governance: who has authority to decide which properties get sacrificed, and how affected stakeholders can contest and revise those choices. The proposal is property cards — in the spirit of model cards, a mandatory disclosure of what the alignment pipeline guarantees, what it sacrifices, and who authorized that.

The process view is not this paper’s invention. Carichon et al. (arXiv:2506.01080, June 2025), which it cites, already carried the verdict in its title — AI alignment must be a dynamic and social process. This paper’s contribution is to decompose the process view into a checklist of properties and use impossibility theorems to show which items cannot coexist.

## Row by row

The comparison uses four short names: **the theory paper** for Fitting the Practice, Not the Works: A Human-Referential Theory of AGI; **the methodology paper** for Fitting the Practice: A Data Methodology for Frontier Model Training; **the tool paper** for AI Is Always a Tool: Operational Autonomy and Practice Attribution; **the three-words paper** for AGI in Three Words.

| The Impossibility paper | Where the fitting theory stands |
|---|---|
| Alignment is an ongoing, resource-bounded process; it cannot be established once and for all | Theory paper: fitting is a continuously maintained relation; fitting lag exists structurally, and collection must be perpetual (the perpetual collection protocol) |
| Preferences are constructed; the system shapes the preferences it learns (crack 1) | Tool paper: the loop feeds on itself; the direction signal must come either from ongoing human practice or from a human-written verdict delegated to verifiers |
| Whose target is unclear; stakeholder demands conflict (crack 2) | Tool paper: position is characterized by three interfaces — goal setting, evaluation standards, deployment gating; whoever holds the interfaces holds the position |
| Behavior is not proof of alignment (crack 4) | Tool paper: behavioral, capability, and practice attribution are three layers; each upgrade drops a condition; three-words paper: epistemic readings must carry measurement and behavioral warrant |
| Aggregation impossibilities (Arrow, Sen, List–Pettit, Gibbard–Satterthwaite) | Three-words paper: the reference frame must be declared; quantification cannot substitute for declaration — these theorems are the formal reason why |
| Recursive curation: the developer moves first; the community cannot keep its own preferred outcomes | Tool paper: the deployment-gating interface; the verdict lies in data quality, not data provenance |
| Property cards: disclose what is guaranteed and what is sacrificed | Methodology paper: disclosed realization; theory paper: falsification clauses |
| Computing the aligned action is not free (crack 6) | Not yet treated — runtime resources and timing are the inference-layer gap the program has reserved for follow-up work |

Seven of the eight cells match; the one empty cell states where it goes. The overlap is real, and it does not stop at slogans.

## What the Impossibility paper gives, and what it does not

**The impossibility mapping.** The three-words paper argues: the reference frame must be declared; quantification cannot replace declaration. Until now that was a claim internal to one theory. It now has formal backing — every fixed aggregation rule sacrifices some desirable properties, and that is a theorem, not a stance. Declaration is not a courtesy; it is the space mathematics leaves open.

**The recursive-curation model.** The Alignment Game formalizes the self-feeding loop: first-mover advantage, path dependence, a community that cannot preserve its own preferred outcomes. This result gives the tool paper’s deployment-gating interface a model-level factual basis: gating power is not a posture question; it decides in whose direction the long-run distribution converges.

**The safety layer.** The tool paper asks who holds the interfaces; the safety layer asks what the machine side can still catch after alignment fails. One side asks about power, the other about backstop. Together they make a complete governance story.

**Redefining the fitting object.** All of the Impossibility paper’s argument — aggregation, curation, the safety layer — sits downstream of one choice: what the system is to learn is given in advance as “human preferences”. The theory paper makes that upstream choice itself the question: is the object being fitted living practice, or a frozen stock of finished works? This choice decides what the loop takes as input, and it decides the failure mode: a loop fed finished works learns the statistics of finished works; hallucination is the natural extension of those statistics into empty regions, not a malfunction.

**An executable protocol.** The Alignment Game assumes an abstract filter. The methodology paper writes the filter itself as a five-stage auditable pipeline — coverage, ingestion, failure records, injection floor, verification ladder — with disclosed realization and coding reliability. The abstract community curation within the Alignment Game now has an inspectable design space.

**The interface checklist.** Challenge five asks: who decides what gets sacrificed, and how can the affected contest it. The tool paper turns “who” into three interfaces that can be checked item by item in any product, with a falsification clause: if all three interfaces migrate away from the human side, the tool thesis fails.

**Layered attribution.** Challenge two asks: is the influence endorsed by the person affected. The tool paper’s three layers of attribution take the question apart: behavioral, capability, and practice attribution are different things; endorsement is a judgment at the practice level, not a preference-satisfaction event. Later satisfaction is not endorsement — the Impossibility paper makes this point itself; the three layers give it structure.

## The real differences

**The central difference is the fitting object.** The Impossibility paper asks how to aggregate preferences and how to govern trade-offs — a question that already presumes the target is a given thing to be optimized. Our answer: ask about the object first. Practice regenerates daily; a finished work is frozen the moment it is completed. Alignment aimed at works, however refined, maintains an archive of finished goods. This is not an oversight in the Impossibility paper — it has its own tradition and its own question. But it is the fork in the road for every downstream question: what the filter takes as input, how the lag is computed, where failure shows.

**The second difference is the logical status of declaration.** On the Impossibility paper’s side, disclosing trade-offs is a governance recommendation — property cards are a practice worth adopting. On our side, declaring the reference frame is a constitutive requirement of any intelligence claim: without a declared reference frame, a claim has no legal passage between layers, and quantified scores cannot substitute. A recommendation may be adopted or declined; a constitutive requirement, unmet, leaves the claim with nowhere to stand. The Impossibility paper’s title asks what must be sacrificed — our answer: the question is not what to sacrifice, but who declares, under which reference frame, to which layers.

## References

- Amit Sarker, Shlomo Zilberstein, Moumita Choudhury, Mason Nakamura, Saaduddin Mahmud. The Impossibility of Universal Alignment: What Must Be Sacrificed? arXiv:2612.04420, 2026.
- Fitting the Practice, Not the Works: A Human-Referential Theory of AGI. DOI: 10.5281/zenodo.23391808
- Fitting the Practice: A Data Methodology for Frontier Model Training. DOI: 10.5281/zenodo.23488465
- AI Is Always a Tool: Operational Autonomy and Practice Attribution. DOI: 10.5281/zenodo.24744012
- AGI in Three Words: The Formal Definition of Intelligence and the Exchangeability of Reference Frames. DOI: 10.5281/zenodo.25000897
- Florian Carichon, Aditi Khandelwal, Marylou Fauchard, Golnoosh Farnadi. The coming crisis of multi-agent misalignment: AI alignment must be a dynamic and social process. arXiv:2506.01080, 2025.
- Ali Falahati, Mohammad Mohammadi Amiri, Kate Larson, Lukasz Golab. The alignment game: A theory of long-horizon alignment through recursive curation. AAAI 2026.
