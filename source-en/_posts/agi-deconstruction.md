---
title: 'The Ultimate Definition of AGI: Nine Questions'
date: 2026-12-09 17:30:00
categories: [技术]
og_image: '/images/agi-deconstruction-social-preview.png'
citation_title: 'AGI in Three Words: The Formal Definition of Intelligence and the Exchangeability of Reference Frames'
citation_author: 'Yugui Yu'
citation_publication_date: '2026/12/09'
citation_doi: '10.5281/zenodo.25000897'
citation_pdf_url: 'https://github.com/yuyuguilab/agi-deconstruction/raw/main/paper.pdf'
tags: [AI, AGI, human-referential fitting theory, AGI definition, reference frame, exchangeability, nine layers]
description: 'Definitions of AGI have long failed to converge: universal intelligence, the Levels of AGI matrix, the economic clause, psychometric models, time horizons --- each has its champions and each has been rebutted. The paper AGI in Three Words: The Formal Definition of Intelligence and the Exchangeability of Reference Frames starts from an observation: the contending sides share one unexamined assumption --- AGI is a single object, and the only problem is to find its correct definition. The paper gives up that assumption and splits the abbreviation into three words belonging to three kinds of concepts: intelligence is a capability concept, generality a reference-frame concept, the artificial an artifact concept; together they raise nine questions that can be answered separately and can fail separately. On this basis the paper establishes three results: the formal definition of intelligence (a capability characterization whose form does not depend on the content of any reference frame); the declaration of the reference frame (generality is not a degree but a coverage claim, which must state whose practice is covered and whose performance is the standard); and exchangeability (reference frames are replaceable in form, so the human-referential stance is not human chauvinism). Seven current definitions are read layer by layer, the reading of generality as learning ability is answered, and the Earthbound value of the reference frame with its four grounds, and the nine questions of an AGI declaration are given.'
---

Universal intelligence defines intelligence as the ability to achieve goals in a wide range of environments; the Levels of AGI matrix ranks systems into tiers; the economic clause writes "most economically valuable work" as the bar; psychometric models convert AGI into a battery of cognitive tests; time horizons locate a system by how long tasks take. Each definition has its champions, each has been rebutted, and the debate has not converged.

These debates share one unexamined assumption: AGI is a single object, and the only problem is to find its correct definition. *AGI in Three Words: The Formal Definition of Intelligence and the Exchangeability of Reference Frames* gives up that assumption, and its move is direct: split the abbreviation. The three words of AGI belong to three kinds of concepts, and together they raise nine questions that can be answered separately and can fail separately.

## Three words, nine questions

**Intelligence is a capability concept** --- it asks what a system can cover relative to an environment. **Generality is a reference-frame concept** --- it asks relative to what. **The artificial is an artifact concept** --- it asks who made it, for whom, and where it stands.

The three words each raise a group of questions, nine layers in total:

- **Capability** (intelligence): which tasks, within an environment class, the system covers;
- **Reference frame** (generality): relative to what --- which practice open set P it covers, whose performance T is the standard of attainment;
- **Implementation** (the artificial): how it came about --- fitted to the flow of practice, or to the stock of works;
- **Maintenance** (generality, the artificial): how it is kept --- practice regenerating, snapshots updating, the fitting time lag;
- **Epistemic** (generality): what evidence counts as attainment;
- **Performance** (generality): how it is measured;
- **Normative** (the artificial): where it should stand;
- **Institutional** (the artificial): who decides, who verifies;
- **Self-reference** (the artificial, generality): once the system is woven into a practice, the practice changes with it.

Why these nine? Two criteria decide what counts as a layer: it answers a question no other layer answers, and it can fail independently. Four other items are often taken as layers of the AGI definition but are not: mind and subjecthood --- answered by another criterion, not a layer of the AGI definition; autonomy levels --- a parameter of how far the attempt link is executed by whom; the hardware substrate --- an engineering fact beneath the implementation layer; decompositions of cognitive ability --- an internal decomposition of the capability layer.

The nine layers are not a new vocabulary but a locating table: place any sentence of the form "X is AGI" on it, and you can see at once which layers it answers and which it skips.

## The formal definition of intelligence: capability characterization

Take the first word. **Intelligence is the capability characterization A(S, E) of a system relative to an environment class** --- its form does not depend on the content of any reference frame.

The definition looks plain, and its strength shows under objection. Cultural relativism says: standards of intelligence vary across cultures, and there is no neutral standard. The answer: the evidence of relativism falls on content and expression --- cultures differ in the samples and interpretations they give of "what counts as smart" --- but the form of the capability characterization does not change with them: changing the culture changes the value of A(S, E), not the form A(S, E).

**Knowledge is inside this characterization, not outside it.** "Having knowledge is not the same as having intelligence" is a common sentence; laid on the nine layers, it gets a different reading at each. At the capability layer, what a system knows is how far it covers tasks involving answering, explaining, and applying a class of content; knowledge is the level of coverage, skill-acquisition efficiency is its growth rate, and the two are two readings of one capability characterization. At the implementation layer, works are the record of knowledge that can be told, practice is knowledge in use --- the philosopher of science Michael Polanyi said "we can know more than we can tell", and what gets compressed away is judgment in use and the process of getting things wrong. At the maintenance layer, knowledge is the part that goes stale: the snapshot stops at the training cutoff while practice moves on, and the distance between them is the fitting time lag. At the epistemic layer, being able to say is not the same as knowing: hallucination is exactly the case of "generating answers continuously without covering getting them right".

The capability characterization is not bounded by species either. The octopus has the largest nervous system among invertebrates, and observational learning has an experimental record in octopuses; for the octopus, a capability characterization can be given, and has been given --- relative to the environment class corresponding to its way of life. The lion sentence of the philosopher Wittgenstein, "if a lion could talk, we could not understand him", states a condition on understanding, not a limit on description: it does not say that the capabilities of a lion or of another civilization cannot be described. What animals lack is the other two sides: what counts as "the knowledge one should have" is a declared sample, and the side of tellable works is empty --- they have only knowledge in use.

## Generality: a coverage claim, not a degree

Now the second word. **"general" is not a degree of intelligence but a coverage claim** --- which practice open set P is covered, whose performance T is the standard of attainment. Intelligence is not bound to a reference frame; generality must declare one. There are no reference-free measures of generality, only measures that leave their references unwritten. An undeclared P is a hidden declaration.

P is not a fixed task list. It is an open set of practice: constituted by practice, regenerating across individuals, drifting over time. Coverage that holds on today's P is not guaranteed to hold on the P after it drifts, and the distance between them is the fitting time lag. P must also be the flow of practice, not the stock of works --- the stock has a wall, the flow does not; this is the temporality clause of [Fitting the Practice, Not the Works](/technology/agi-fitting-theory/).

Read the seven frequently cited definitions on the nine layers, and the structure of the debate becomes clear at once:

- **Universal intelligence** (the definition of Shane Legg and Marcus Hutter; Legg is a co-founder of DeepMind, Hutter is the originator of AIXI): intelligence measures an agent's ability to achieve goals in a wide range of environments --- it answers the capability layer; but the reference machine on which the weighting depends and the reward built into the environment both enter the definition, without appearing as declarations.
- **Skill-acquisition efficiency** (François Chollet, author of Keras and originator of the ARC benchmark): intelligence is the measure of the efficiency of skill acquisition --- it answers the prior side of the reference-frame layer and efficiency at the capability layer; but which slice of practice the new tasks are drawn from is given by the sampling of the test.
- **The Levels of AGI matrix** (Morris et al.): AGI as "at least as capable as a human at most tasks" --- it answers part of the reference-frame layer plus the epistemic and performance layers; but which sampling of the human practice open set "most cognitive tasks" corresponds to is left to concrete benchmarks.
- **The economic clause**: AGI as "highly autonomous systems that outperform humans at most economically valuable work" --- it answers a subset of the reference-frame layer; but by what sampling "most" is taken, and all epistemic declarations, go unanswered.
- **The psychometric model definition**: AGI as "matching the cognitive versatility and proficiency of a well-educated adult" --- it answers the reference-frame layer and the performance layer; but the model is the sample structure of human intelligence, and "well-educated" limits the population.
- **Time horizons** (Kwa et al.): the tasks a system completes at a 50% success rate that typically take humans a given time --- it answers a scalar at the performance layer; but the authors themselves list the external validity of their results as a limitation.
- **The cognitive taxonomy** (Burnell et al. of DeepMind): general intelligence decomposed into ten cognitive faculties --- it answers an internal decomposition of the capability layer; but which tasks represent each faculty is left to the benchmarks.

Of the seven definitions, not one answers all nine layers; nor are the definitions mutually incompatible --- they rarely give opposite answers to the same question, and instead each skips different layers. The four operationalizations of generality are explained by the same move: task range, environment openness, skill-acquisition efficiency, and autonomy level are incompatible because they do not live on the same layer.

The most popular of these readings treats learning ability as "generality" itself. Psychology does not accept it either: Gignac and Szodorai, writing in the journal Intelligence in 2024, note in their discussion of the definition by Chollet that learning is only one of the many sub-dimensions of human intelligence, and that a definition centered on it needs a broader conceptualization. This reading gets one thing right --- generality does require continued acquisition --- but it cannot take three steps. First, the requirement follows from the openness of P, lives on the maintenance layer, and is not the definition of "general" itself. Second, learning alone does not say what is covered: models trained on recursively generated data collapse --- the study published in Nature by Shumailov et al. in 2024 shows that the tail of the original content distribution disappears --- the loop keeps running while coverage shrinks. Third, "novel" must say novel for whom: a domain that is novel for the snapshot but inside human practice lets the loop take its direction signal from the products of practice; a domain novel for humans as well leaves feedback only from nature or from the model itself, and in the latter case the loop has no independent direction signal.

## Reference frames can be exchanged

That leaves the question the third word raises: can the reference frame be exchanged? Yes --- in form. Change P and T, and the relational form of the layers is preserved while the content is not; the content is declared by each practice subject itself. For a non-Earth civilization the same formal structure holds, but the inference has no operational content --- it is a future condition, not an empirical claim.

This answers a common charge: is fixing the reference frame on human practice human chauvinism? Human chauvinism requires two assertions --- that intelligence takes humans as its sample, and that the human sample form enters the definition of intelligence. The [human-referential fitting theory](/technology/agi-fitting-theory/) needs neither assertion --- it claims AGI should be measured against human practice rather than its works --- yet the form of intelligence is independent of civilization, and the human P is only that form's instantiation and normative choice on Earth. [Four Concepts, Four Types](/technology/four-concepts/) cites and accepts the reversal by Chollet: a human-centered reference frame is not only legitimate but necessary, because technology serves humans --- but it must be declared explicitly; legitimacy comes from the declaration, not from the default. The word "artificial" stands on the same side: AGI is by definition the artifact of some practice subject, and declaring P to be that subject's practice open set is what the word means anyway.

**The human-referential stance is therefore not chauvinism; it is a declaration written out, which can be named, replaced, and rebutted.** By contrast, a measure that buries its value in formal choices (the environmental weighting of universal intelligence, for instance) cannot be moved; it simply stops appearing in a criticizable form --- the authors of universal intelligence themselves recorded this point as an unsolved problem.

There is a finer misalignment in these debates: reading the content of one layer as the conclusion of another. These slides come in thirteen types --- three diagnosed by Four Concepts, Four Types (operationalism, the fallacy of parts, criterion promotion), one opposed by Fitting the Practice, Not the Works (stock standing in for flow), and nine new ones --- for example, "reading learning ability as generality itself", "the relativist inference", and "reading cultural plurality as multiple reference frames". Most of the misalignments in the debate can be matched to a row of this table.

## The Earthbound value: human practice

Since the reference frame can be exchanged, the human-referential fitting theory declares the Earthbound value of the reference frame to be human practice --- a declaration that needs grounds. There are four:

1. **Technology serves humans** --- intelligent systems on Earth are built by humans, used by humans, and evaluated under criteria set by humans; this clause lives on the normative layer.
2. **The temporality clause** --- on Earth, human practice is the source of the direction signal; systems can generate their own training data, but the direction of those flows is either supplied continuously by human practice or written once by humans and executed by verifiers --- a derivative of the direction given by human practice, not another reference frame. This clause lives on the implementation and maintenance layers.
3. **Verifier attribution** --- remove the direction signal, or replace it with the model itself, and the loop loses direction: it optimizes the criterion instead of the task, or collapses as the tail of the distribution disappears. Fixing the reference frame on human practice fixes at once the source of T and of the direction signal. This clause lives on the institutional layer.
4. **Fallibility** --- the failure condition is already written: if a verification standard appears that stabilizes without any human reference, the second and third grounds fail together. What the four grounds give jointly is not necessity but the failure conditions of the declaration.

## Nine questions

An AGI claim is therefore not one sentence but a declaration that must answer layer by layer. The nine questions:

1. Capability: relative to which environment class, covering which tasks and difficulty segments?
2. Reference frame: which sampling of which human practice open set is P? Compared with whose performance, T?
3. Implementation: fitted to the flow of practice or the stock of works?
4. Maintenance: update cycle and fitting time lag? Expected behavior once updates stop?
5. Epistemic: what evidence counts as attainment?
6. Performance: what measurement? Is the measuring instrument independent of the measured system?
7. Normative: where does the system stand? Who holds goal setting, the verification standard, and the deployment gate?
8. Institutional: who decides, who verifies?
9. Self-reference: has the system already been woven into the practice it fits? How is contamination guarded against?

The nine questions need not appear in every sentence, but **a claim is valid only within the layers it has answered**: what answers only the performance layer is a score; what answers down to the reference-frame and epistemic layers is an evidenced coverage claim; only what answers all nine is a complete AGI declaration. Future AGI claims need not first argue "is it or is it not" --- locate them by the nine questions first. The debate will not end because of this, but the next round can stop talking past each other --- starting by saying which layer each side is answering.

Full paper: [GitHub](https://github.com/yuyuguilab/agi-deconstruction) | [DOI 10.5281/zenodo.25000897](https://doi.org/10.5281/zenodo.25000897)
