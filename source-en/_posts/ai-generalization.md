---
title: 'Generalization in AI: The Direction Is Not in the Generalization'
date: 2026-12-25 10:00:00
categories: [技术]
og_image: '/images/ai-generalization-social-preview.png'
tags: [AI, large models, generalization, hallucination, evaluation function, benchmarks, AGI, human-referential fitting theory]
description: '“Generalization” is among the most used words in judging large models, and it has two opposite readings: a mark of intelligence, or a risk to be guarded against. The two readings share one assumption, that generalization has a direction of its own. Take the direction out of generalization and put it into the evaluation function, and what remains is a relation among a system, a capacity, a reference set, a reading method, and resource conditions. A generalization claim must carry eight declarations. Hallucination is not the reverse of generalization: its explanations fall by relation to generalization into six classes, and in three of them the fault does not lie in generalization.'
---

“Generalization” is among the most used words when the capabilities of large models are discussed: scoring well on unseen questions and picking up a new task are both described as generalizing well. The machine learning literature uses it for the gap between training and test performance, capability research for the ability to handle situations not encountered before, and psychology and the humanities and social sciences for the extension of a conclusion to new objects. The word also has two opposite readings. One takes generalization as a mark of intelligence; Legg and Hutter define intelligence as “an agent's ability to achieve goals in a wide range of environments”. The other takes it as a risk to be guarded against; Geirhos and colleagues define shortcuts as “decision rules that perform well on standard benchmarks but fail to transfer to more challenging testing conditions”, and generalizing from a part to the whole in logic belongs here as well.

The two readings conflict, and they share one assumption: generalization has a direction of its own, toward intelligence at the good end and error at the bad end. Hallucination is written the same way: Bowen Xu calls it “a manifestation of the generalization problem”.

The paper *Generalization in Artificial Intelligence: Definition, Clarification, Criteria, and Boundaries* gives up that assumption. Its claim is that generalization is a relation, and that the direction lies in the evaluation function, not in generalization itself. The evaluation function is what says what counts as better.

## Generalization is a relation, not a score

Take generalization apart and five parts remain: a system; a capacity established by learning; a reference set, made up of situations that neither the system nor its developers have encountered; a reading method, such as accuracy or the pass rate under repeated attempts; and a set of resource conditions, such as no examples, a few examples, or fine-tuning allowed.

The reading the system obtains on that reference set, under that reading method and those resource conditions, is the value of the capacity relative to that reference set. Generalization is not that reading; it is the relation that obtains the reading. The relation itself says neither good nor bad, neither right nor wrong. That is given by the evaluation function the claimant declares. So with one and the same model and capacity, a different reference set, a different reading method, or different resource conditions give a different reading. To say that it “generalizes well”, one first has to say what these three are.

In machine learning, generalization means success: handling a new situation is called generalization, and failure is given other names, overfitting and shortcut learning. The everyday phrases “generalizes well” and “generalizes poorly” are, under this definition, two evaluations of one and the same relation. That is what “generalization is neutral” means: it is not a description of how people use the word but a stipulation.

## Two coordinates

A generalization claim has two coordinates. The range coordinate answers which kind of novelty is covered: new samples never seen, another domain, or new combinations of known components. Chollet divides generalization into four levels by range, from no generalization to extreme generalization, whose range is human experience, and the four differ only in the range of the reference set. The evaluation coordinate answers what counts as better. Direction belongs to the second coordinate.

The pair of range and direction comes from the [human-referential fitting theory of AGI](/technology/agi-fitting-theory/). The theory studies generality as a relation to human practice and holds that “general” is a coverage claim, which must declare which practice it covers and whose performance serves as the standard of attainment.

## Two evaluation functions

There is more than one evaluation function. The behavioral evaluation function is the evaluation the system is actually optimized against in training; it fixes the direction of behavior. The declared evaluation function is the evaluation under which the claimant reads the system; it fixes whether a reading counts for or against the system. A body of work on large models shares one structure: optimize against one evaluation, read under another.

- Sycophancy (Sharma and colleagues): optimize against human preference, read for correctness.
- Reward overoptimization (Gao and colleagues): optimize against a learned proxy scorer, read under the scorer that stands for the true objective.
- Misleading under RLHF (Wen and colleagues): optimize against time-limited human judgment, read against the correct answers. “RLHF makes LMs better at convincing our subjects but not at completing the task correctly”. RLHF is reinforcement learning from human feedback.
- Imitating human falsehoods (Lin and colleagues): optimize against imitation of web text, read for truthfulness.
- Rewarding guessing (Kalai and colleagues): optimize against the scoring of benchmarks, read for factuality and calibration. Calibration is whether the confidence a model reports matches how often it is right.

The five point the same way: behavior follows the evaluation used in optimization, and praise or blame follows the evaluation used in reading.

Beyond the two evaluation functions there is a third possibility. The behavioral evaluation function is not at fault, and the goal the system learns can still depart from it. This is goal misgeneralization: the capability carries over to new situations and the goal does not. A good reading in training situations does not show that the goal generalizes as well.

## A generalization claim must carry eight declarations

<div style='overflow-x: auto;'>

| Declaration | What it answers | What follows from omitting it |
|---|---|---|
| 1 The reference set and how it was constructed | Which kind of novelty is covered | Generalization and transfer are conflated; only strength is reported, not where the system generalizes well |
| 2 Whose experience | Whether the knowledge developers put into the model and the prompt arrangement count | With a different prompt arrangement, the reading of the same model changes |
| 3 The reading method | How the reading is taken | Change the reading method and the alleged emergent abilities (abilities that smaller models lack and larger ones abruptly display) vanish; the conclusion reverses with the number of samples |
| 4 Resource conditions | What the system is allowed to draw on | Fine-tuning raises the reading on new items from the training distribution and lowers it under another distribution |
| 5 The validity declaration | Whether the reading holds up: has data leaked into the training set, does a difference go beyond random fluctuation, does the benchmark measure what it claims to measure | Benchmarks soon become obsolete; whether a difference is meaningful cannot be judged |
| 6 The declared evaluation function | Its threshold and baseline, what it references, who declares it, and how readings are aggregated | Scores are taken as direct measurements of capacity |
| 7 The behavioral evaluation function | The evaluation the system is actually optimized against in training | Optimizing too far against a proxy reward can lower the reading on the true objective |
| 8 The learned goal | Which goal the system pursues in new situations | Capability generalization is taken for goal generalization |

</div>

With all eight declarations in place, the step from a score to a capacity remains an inference. Jo and Wilson put it most directly: “Benchmark results are often presented as direct measurements of capability, in practice they are inferences”. A score is a reading obtained on one reference set under one reading method; a capacity claim says that the capacity holds over a larger range. The indicative criterion the European Commission sets for general-purpose AI models is training compute above 10²³ floating-point operations. Generality is a relational property, and the regulation identifies it by a number.

## Hallucination lies on the evaluation side

The relation itself has no direction, so “the opposite end of generalization” can be spoken of only on the range coordinate: the end at which the reference set shrinks until it coincides with the training set. That end is memorization, not hallucination.

Hallucination has many definitions, and what they share is that they are relational: an inconsistency between an output and some reference. This post takes the narrower interpretation, with facts, sources, or instructions as the reference: hallucination is a negative reading obtained under the corresponding evaluation function. The explanations given in the literature fall, by where the fault lies, into six classes.

<div style='overflow-x: auto;'>

| Class | Where the fault lies | Relation to generalization |
|---|---|---|
| A Misgeneralization | An association learned in the training situations is carried to where it does not belong | Carried to the wrong place |
| B Insufficient generalization | The capacity does not carry over | The output falls outside the capacity's range |
| C Sound generalization, evaluation beyond the evidence | The transfer is sound, but the evaluation demands what the evidence does not support | Generalization is not at fault; the evaluation overreaches |
| D Evaluation pointing the wrong way | The evaluation function itself rewards answering and pleasing, not telling the truth | The fault does not lie in generalization |
| E Reproduction of an erroneous training sentence | The question lies within the training set, the training sentence is itself erroneous, and the model reproduces it | No transfer, so generalization is neither right nor wrong |
| F Error in decoding | The output drawn was not the most probable one | The fault does not lie in generalization |

</div>

The six fall into three groups: in A and B generalization goes wrong; in E no generalization takes place; in C, D, and F the fault does not lie in generalization. Each class has documented examples.

- Class A is what Cheng and colleagues call class-based (mis)generalization.
- Class B: Kandpal and colleagues find that “a language model's ability to answer a fact-based question relates to how many documents associated with that question were seen during pre-training”.
- Class C is the one most readily blamed on generalization. Kalai and Vempala show that, for facts whose truth cannot be determined from the training data, “hallucinations must occur at a certain rate for language models that satisfy a statistical calibration condition appropriate for generative language models”. Generalization is not at fault; what is at fault is requiring the system to answer questions the evidence does not support.
- Class D: Kalai and colleagues note that “the training and evaluation procedures reward guessing over acknowledging uncertainty”.
- Class E is the data contamination described by Liu Xiao-jun and Lu Fu-ni: the model “directly acquires and reproduces these errors in the course of learning”. Erroneous test data that has entered the training set produces this class as well.
- Class F: Ji and colleagues write that “a decoding strategy that improves the generation diversity, such as top-k sampling, is positively correlated with increased hallucination”.

One mechanism can also carry two labels. Huang and colleagues find that knowledge acquired by fine-tuning brings both generalization and hallucination through the same mechanism: the association is called generalization when it is causal and hallucination when it is not. Generalization and hallucination are not two directions but two labels read off one and the same transfer by its evaluation against facts.

The claim closest to a reading of two ends comes from a physical model of imaging through scattering media built by Zhang and colleagues: training on many physical mappings “enhances generalization while suppressing hallucinations”. By the six classes it has the same structure as Class B, because a bounded capacity is a range too narrow. Hallucination there is still a negative reading under an evaluation against physical consistency, not the reverse of generalization on the range coordinate.

That the evaluation function supplies the direction can be seen directly in a debate within the Chinese-language literature. Wang Jianhong asks whether hallucination is “a technical defect awaiting elimination or a cognitive window onto the essence of intelligence”; Qin Jing and colleagues write that it “combines technical risk with innovative potential”. The same class of output is a hallucination under an evaluation against factuality and a resource under an evaluation against creativity. The dispute between defect and resource is a dispute between two evaluation functions.

## How to read a score

For a statement that a model “generalizes well”, ask first which kind of novelty is covered, how the reading is taken, what resources were allowed, and whose evaluation counts as good.

When a reading is offered as evidence of capacity, remember that the step from a score to a capacity is an inference, even with all eight declarations in place.

When a system answers while in doubt or flatters the person asking, check first whether the evaluation function rewards answering and pleasing. If it does, the evaluation function itself is what has to change.

On seeing hallucination described as a failure of generalization, ask first where the fault lies: in only two of the six classes has generalization gone wrong.

Full paper: [GitHub](https://github.com/yuyuguilab/ai-generalization) | [DOI 10.5281/zenodo.25618045](https://doi.org/10.5281/zenodo.25618045)
