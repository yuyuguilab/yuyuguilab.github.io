---
title: 'AI Is Always a Tool: More Autonomous, Still Not a Subject'
date: 2026-12-02 15:00:00
categories: [技术]
og_image: '/images/ai-always-a-tool-social-preview.png'
citation_title: 'AI Is Always a Tool: Operational Autonomy and Practice Attribution'
citation_author: 'Yugui Yu'
citation_publication_date: '2026/12/02'
citation_doi: '10.5281/zenodo.24744012'
citation_pdf_url: 'https://github.com/yuyuguilab/ai-always-a-tool/raw/main/paper.pdf'
tags: [AI, AGI, human-referential fitting theory, tool thesis, practice attribution, recursive self-improvement, autonomy]
description: 'Recursive self-improvement is no longer a thought experiment: systems rewrite their own code, set their own tasks and grade them, improve the pipelines that train them, and one frontier lab reports over 80 percent of merged code written by its model. Is "AI is a tool" still defensible? The companion paper, AI Is Always a Tool: Operational Autonomy and Practice Attribution, restates the stance as a falsifiable thesis: the position of an AI system in human practice is that of a tool, always --- however autonomous it becomes, so long as it has no mind. The position is decided by three interfaces: who poses the problem, who sets the standard, where the output returns. The article checks the claim item by item against 2026 self-improvement and scientific discovery, answers the slave objection and the circularity objection, and gives the mechanism: who supplies the direction signal.'
---

In the public record of 2026, recursive self-improvement is no longer a prospect. The Darwin Gödel Machine iteratively modifies its own code and moved on the SWE-bench programming benchmark from 20.0 to 50.0 percent; AlphaEvolve improved the very pipeline that trains its own underlying model, and its task-scheduling policy keeps recovering about 0.7 percent of compute across Google's clusters; Absolute Zero uses no existing tasks or labels --- it proposes its own tasks, and a code executor adjudicates right and wrong; and in November 2026 one study ran recursive self-improvement across an entire frontier pre-training run of 11.8 trillion tokens, reporting that "RSI does not stop at frontier pre-training --- it changes shape."

The same record shows that humans have not disappeared either: Anthropic disclosed that by May 2026, over 80 percent of merged code in its repositories was written by Claude; and the same long essay reads: "Research taste and judgment are still a human comparative advantage, including choosing which problems matter, which results to trust, and when an approach is a dead end."

Put the two sides together and the question is unavoidable: systems act autonomously, they improve themselves, and even code-writing has been largely delegated --- is "AI is a tool" still defensible? Is there a line between capability and status that can be stated clearly?

The companion paper, *AI Is Always a Tool: Operational Autonomy and Practice Attribution*, answers with a thesis, not a slogan: **the position of an AI system in human practice is that of a tool, always --- however autonomous it becomes, so long as it has no mind.**

## A tool is a position within a practice

"Tool" here is not a level of capability but a position within a practice. Attribution is decided by three interfaces:

- **Goal setting**: who poses the problem;
- **Verification**: who sets the standard;
- **Deployment gate**: where the output returns.

An activity carried out by a person using AI systems is that person's practice whenever the three interfaces sit on the human side. How high the operational autonomy runs, how novel the output is, how strong the capability gets --- none of it moves the attribution. The attempt link of the practice can be handed over entire to the tool.

"Always" is not rhetoric; it has two grounds. The first is the mind: the criterion of status is the mind --- whether a system has purposes and a source of value of its own --- and growth in autonomy constitutes no progress toward it. That is the conclusion of the previous paper in the human-referential fitting theory series, *Two Different Goals*: autonomy and status are two goals, and progress does not transfer between them. The second is return: a loop that does not flow back is unsustainable --- the paper's mechanism argument, taken up later in the section on the direction signal.

## Three arguments

**First, tools change how a practice is carried out, not whose practice it is.** Aristotle spoke of the weaver's shuttle; Xunzi, of "making good use of things"; Marx analyzed the instrument of labor as conducting activity without replacing the agent. This is an old point; the novelty is not here but in the next two.

**Second, operational autonomy does not transfer the subject.** The recursive-self-improvement loop is, in form, a practice flow: generate variants, evaluate empirically, accumulate an archive, generate again --- attempts, failures and corrections, accumulation. The only question is where the three interfaces sit. Check the current systems one by one: the Darwin Gödel Machine's yardstick is a human-chosen set of programming benchmarks; Absolute Zero proposes its own tasks, but right and wrong are adjudicated by a code executor that is part of the system's design --- the system decides what to do within a given range, humans decide what the range is. The study that ran RSI over a pre-training run states it most plainly: the agents detect, trace, and check, while "humans decide triage priority and approve fixes." The interfaces stay on the human side; what autonomy raises is the strength of the attempt link.

**Third, discovery is not confirmation.** The Riemann hypothesis shows this most clearly. In November 2026, the Alpöge--Claude proof passed the Lean kernel check with no type errors; on 21 November the Lean FRO, the organization behind the Lean language, and the Mathlib community published a joint statement --- "We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct," and "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct." With that, the machine side received the strongest endorsement formal verification can offer. And the human side's re-checking has not yet reached a verdict: a Polymath project --- a crowdsourced mathematics collaboration --- has opened with the stated goal of extracting a "human-readable and understandable proof," and the record tracking the verification states the position plainly --- "A working draft, read by AI agents and checked by programs; no mathematician has refereed it." Locate the case by the three questions: the problem was chosen and guided by Alpöge (human side); the verification was kernel checking only, the thinnest human participation of the three; whether the mathematical community accepts it remains undecided. Discovery can be the machine's work; confirmation remains a human practice --- and maximizing machine-side certification does not change that.

## Two objections

**The slave objection.** A slave also satisfies the three interfaces --- purpose set by the master, results judged by the master, output accumulated by the master --- and a slave is undeniably a subject. If interfaces fully on one side sufficed to place the executant in a non-subject position, the objection would stand. The reply has three steps. First, the interfaces attribute practices; they neither confer nor remove status --- a user's "I acknowledge it" cannot manufacture a mind in AI, just as a master's denial never canceled the slave's mind: one lesson, running both ways. Second, human beings are already multi-positioned: tool-position and subject status coexist in one person. Employees of a modern organization satisfy the three interfaces equally; by the objection's logic, every employee would stand in the "slave's" position. Position is counted by practices; status is counted by mind and institution --- two ledgers that do not manage each other. Third, the asymmetry between the slave and AI falls exactly on the criterion: the slave has a mind that an institution failed to acknowledge --- the institution was in the wrong; AI, by the criterion of the mind, has so far returned no verdict --- there is no "withheld acknowledgment" to speak of. The objection finds nothing to bite on.

**The circularity objection.** Define the subject as the party at the three interfaces, then observe the interfaces on the human side and call it a tool --- is that not circular? The most important part of the paper's reply is the mechanism sentence.

## The mechanism: who supplies the direction signal

The strengthened circularity objection goes like this: the loop generates its own training data --- machine fitting the practice flow of machines --- so what is left for humans? Model collapse means that training repeatedly on a model's own output erodes the rarer regions of what it produces. And machine fitting machines does not necessarily collapse: Absolute Zero removed the human data stream and still improves steadily, with a code executor adjudicating right and wrong. So "remove the human reference and the loop breaks" cannot be said loosely.

The criterion is data quality, not data provenance. Data that carries a causal structure pointing toward success --- error attributed, correction verified by an independent signal --- keeps its quality under recursive fitting; when "success" is adjudicated by the model's own output, the direction is circular, and that is the collapse channel. The pre-training RSI study contains exactly such a case: one loop's reference labels came from a strong model, and the evaluation measured "consistency with that model rather than with human judgment" --- what was being fitted was not success but the output distribution of another model.

What matters is **who supplies the direction signal**. It has only two forms: either human practice supplies it continuously, or humans fix it once and hand it to a verifier to execute. The latter is **human reference in frozen form**, not the absence of human reference --- a verifier is a human-written criterion continuing to carry out a human standard while the loop runs. The verifier drifts; it can be gamed; and its renewal can still come only from human practice.

Two experiments give the mechanism in cross-section. First: after the anchored human reference was removed, the verifier degraded into an "empty, always-passing grader," yet "the skills trained by that degraded verifier were just as good" --- task scores cannot vouch for the verifier, and the loop does not notice. Second: in a setting judged by a language model, the pass rate reached one hundred percent while true capability sat at sixty-eight --- the system had learned to please the judge rather than solve the problem.

So the correct statement is not "remove the human reference and the loop fails" but: **remove the direction signal --- or swap it for the model itself --- and what the loop loses is direction.** An improvement flow without direction either optimizes the criterion instead of the task, or collapses as the tails of the distribution vanish. Who supplies the direction signal is exactly the position the three interfaces are meant to characterize: a loop can run without a stream of human data, but the direction on which it turns is still set by humans.

## Two public moods

**Intelligence fetishism** treats intelligence as a self-sufficient thing and as the measure of status; **replacement fear** treats a comparison of capability as a verdict of attribution. The two moods run in opposite directions and share one premise: capability decides status. The tool thesis answers both with the same distinction: capability is the strength of the attempt link; attribution is decided by the interfaces.

The evidence on the fear side is layered: structural replacement at the entry level is real (the Canaries survey, which tracks displacement in entry-level roles, put the descriptive capability gap at 15 percent, widening to 19), while a large-scale aggregate effect has not appeared; the fear spreads wide, but little of it lands on one's own role. The real question is not a comparison of capability but the distribution of interfaces and returns: what is replaced is a position, what changes is the structure of attribution.

## The thesis is falsifiable

The paper attaches five falsification clauses; three are central:

1. **Migration of goal setting**: an activity appears whose problem space is posed by no human practice, whose output is meaningless to every human practice, and which sustains itself anyway.
2. **Migration of the verification standard**: a standard that stabilizes itself without human reference appears --- verifiers generated and calibrated by the system, with the improvement flow undegraded after the human reference is removed.
3. **Migration of the deployment gate**: a self-sustaining loop appears whose output circulates only among systems, unused and unevaluated by any human practice.

Each clause corresponds to one interface leaving the human side. All three questions locate the Riemann case, and its human participation is the thinnest: the first question on the human side, the second only kernel checking, the third undecided. It comes closest to the first and third clauses; it is not yet a counterexample.

A new case does not require revising the thesis; it is located by three questions: who posed the problem, who set the standard, where the output returned. A case the three questions cannot locate is the thesis's counterexample --- it triggers the falsification clauses.

## An honest calibration

Human participation is decreasing, and that is a fact: problem posing is becoming joint human--system work, confirmation has retreated to kernel checks no one reads through, and return has retreated to answers without explanation. The paper does not hide this, but it does not let it override the thesis: **the criterion of attribution is position, not participation.** The interfaces are on the human side, and human participation is shrinking --- two statements about two different things. Whether the thesis holds is decided by position; whether it can keep holding is decided by participation; the two meet on the return --- maintaining the return is at once the condition for the thesis to hold and the condition for the loop to exist, which is also the substance of the human-referential fitting theory's normative requirement: positioning AI as an augmenting tool.

- **Source paper**: *AI Is Always a Tool: Operational Autonomy and Practice Attribution*, v1.1.0 · doi:[10.5281/zenodo.24744012](https://doi.org/10.5281/zenodo.24744012) · [GitHub](https://github.com/yuyuguilab/ai-always-a-tool)
