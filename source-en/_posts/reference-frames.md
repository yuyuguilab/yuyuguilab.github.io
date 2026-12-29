---
title: 'Measurement and Institutions of Reference Frames in AI: Saying "Close to Human" Means Naming Which Humans'
date: 2026-12-29 10:00:00
tags: [AI, LLMs, benchmarks, human baseline, reference frames, surveys, AI governance, human-referential fitting theory]
categories: [技术]
og_image: '/images/reference-frames-social-preview.png'
description: 'The claim that a model is close to human experts holds relative to some group of people. The paper Measurement and Institutions of Reference Frames in Artificial Intelligence splits the reference behind such claims in two: one drawn from a population needs a sampling declaration, and one written down without sampling anyone needs an authorization declaration. Of 36 public developer documents, only one states all five items of a sampling declaration. A reference can be governed when it has both an independent verifier and an independent party that determines objections.'
---

Ask American adults and 39% expect AI to produce Nobel-level discoveries before 2030. Ask the staff of one AI company and the answer is 91%. The question did not change. The population did. The readings are 52 percentage points apart.

That is one survey published by Anthropic in 2026, and it is the point of the paper Measurement and Institutions of Reference Frames in Artificial Intelligence in one example: before saying how capable a model is, say relative to whom.

## Every claim holds relative to a reference

To say that a model comes close to human experts on a set of problems is to say that it does so relative to the people who solved those problems. To say that a model's answers match the opinion distribution of US adults is to say that it does so relative to the people who were asked. To say that a model's conduct conforms to a specification is to say that it does so relative to a written specification.

Every claim about an AI system lands on a reference of this kind. AGI in Three Words, a paper of the human-referential fitting theory of AGI (see the [theory overview](/technology/agi-fitting-theory/)), states this as a proposition: "There are no reference-free measures of generality, only measures that leave their references unwritten."

Survey research settled the rule long ago: a conclusion that takes a population as its reference states how the population was selected. AI has two half-written rules. The EU AI Act requires the training data of high-risk systems to be "relevant, sufficiently representative", and leaves representativeness to the provider to judge. China's Interim Measures for the Management of Generative AI Services require providers to clearly and publicly state the applicable population, occasions, and uses of the service.

Neither requires anyone to state how people were recruited, sampled, or weighted. Naming the population is not the same as stating how it was obtained.

Three questions follow. How far must a reference declaration go to count as one? Who verifies it? When it is missing or false, who bears the burden of explanation?

## Two kinds of reference, two kinds of declaration

References come in two kinds, and they lack different things.

**The first kind is drawn from a population.** Survey respondents, hired annotators, citizens' assembly members, users who happened to leave records. How far such a claim extends is decided by how the people were obtained: a probability sample extends to the target population with a known error, a convenience sample extends only to people like those obtained. Its declaration cannot stop at the population's name. Such a declaration is called a sampling declaration.

**The second kind draws on no one; it is written down.** Anthropic's constitution describes itself as "the final authority on our vision for Claude". OpenAI's model specification answers "relative to whom" with a chain of command: "Each section of the Model Spec and each message role in the input conversation has a default authority level". Root-level instructions "cannot be overridden by conversational context". The average consumer in EU consumer law and the person of ordinary skill in US patent law work the same way, determined by courts case by case. This kind of reference does not ask what some population thinks; it asks whose instruction to follow.

It needs a different declaration: who wrote the reference; which party outside the author authorized the author, and through what procedure; for what scope the authorization holds; who determines a dispute. Such a declaration is called an authorization declaration. The authorizer cannot be the author, or a company adopting its own specification leaves both authorization and the determination of disputes unassigned.

Whether either declaration works depends on whether three components are in place: declaration, verification, and burden.

## What a sampling declaration states

A claim that takes a population as its reference must answer at least five questions:

| Question | What it asks |
|---|---|
| Population | Who these people are |
| Recruitment channel or sampling frame | How they were obtained |
| Size | How many |
| Weighting and quotas | Any quota, weighting, or claim of representativeness |
| Limitations | Any discussion of the bias these people bring |

Against this checklist, the coding covered 36 public documents from 13 developer organizations, the best-described group in each. Of the 36, 32 contain a human reference group. 29 state the population, 20 state how it was obtained, 14 state the size, only 2 state weighting or quotas, and one states all five.

Change how the population is obtained and the reading moves. Anthropic itself published two surveys, one from nearly 500,000 interviews invited by a pop-up to users and one from a US national sample of 51,993 people weighted to census benchmarks; each conclusion holds only in its own population. The Pew Research Center had a model answer the same questionnaires in place of real panel members, and the mean absolute error across three waves was between 11.2 and 14.7 percentage points.

One more step is easily taken too far: a model's answers match a population's opinion distribution, and the model is said to be aligned with that population. This paper's judgment is that agreement is only how well the model fits this one sample, and at most touches preferences as expressed in survey answers. How the sample was drawn decides relative to whom it holds.

## Three gaps in current institutions

This paper put twelve kinds of institutional arrangement through four questions: who requires the declaration, who records it, who verifies it, and who determines a dispute and bears the burden. Three gaps came out.

**First, it is written down, and mostly no one independent checks it.** Of the twelve, five require stating how people were selected. Only two have it checked by a party independent of the declarant, and both within limits: conformity assessment is mostly self-assessment by the provider; research ethics review checks whether selection was fair, not whether the sample is representative of the claim's scope. No arrangement has an independent party substantively verify whether the population behind an evaluation matches the scope of the claim.

**Second, populations have no dedicated standing to object.** Complaints and appeals concern one decision or one batch of conduct. The EU AI Act has a general complaint channel; the complaint is about the non-compliance, and the complainant need not belong to an affected population. No rule was found that gives a population dedicated standing to object to being taken as the reference, or to being left out of it.

**Third, the independence of verifiers is not secured.** New York City's bias audit is conditioned on the auditor being independent; the rule lists only a few cases that do not count as independent, and auditors, developers, and employers each define how the law is carried out.

## When a reference becomes an object of verification and contest

The United Kingdom's Automated Vehicles Act 2024 sets this out most completely, in four places.

**The reference is a condition of authorization.** Whether a vehicle meets the self-driving test is assessed against the places and circumstances it is intended to drive in; a different place or circumstance can give a different answer.

**A benchmark set by law.** The safety principles in the Act must be framed so that "authorised automated vehicles will achieve a level of safety equivalent to, or higher than, that of careful and competent human drivers". That benchmark is not found by sampling a population; the law sets it.

**Whoever writes the reference is authorized by someone else.** These safety principles are drawn up by a minister of the UK government (the Secretary of State in the Act), not by the companies themselves. When drawing them up, the minister must consult representative organizations, and these must include organizations representing vehicle manufacturers and operators, road users, and road safety. The statement then goes to the UK Parliament and takes effect only if both Houses approve it.

**A tribunal to hear objections.** When an authorization is varied, suspended, or withdrawn, the holder may appeal to a UK tribunal (the First-tier Tribunal). But the Act limits this appeal to the holder of the authorization; other people affected by the vehicle are not included.

So whether a reference becomes an object of verification and contest does not depend on whether it is sampled or authorized. It depends on whether two parties are in place: a verifier independent of the declarant and authorized by a party outside the declarant, who determines the reference; and a party independent of the verifier, who determines objections to it.

## A proposal: who carries declaration, verification, and burden

The proposal starts from the lightest tier.

Verification already runs in the survey industry. The disclosure standards of the American Association for Public Opinion Research state what is to be disclosed, and its Transparency Initiative states who verifies the disclosure and how appeals are handled. Verification can start from a basic step: first check that the five items are present and that quotations match the source, then turn to the sampling method itself.

Burden takes the tiering of US anti-discrimination law. The plaintiff must first produce initial evidence of discrimination; the burden then shifts to the defendant to state a legitimate, non-discriminatory reason; but the ultimate burden of persuading the fact-finder stays with the plaintiff.

Standing goes to those affected. Who may object to a reference is decided by whether they are affected, not by whether they were sampled. Members of a group left out of the sample may still claim that the group should be counted in the reference.

Full paper: [GitHub](https://github.com/yuyuguilab/reference-frames) | [DOI 10.5281/zenodo.25743647](https://doi.org/10.5281/zenodo.25743647)
