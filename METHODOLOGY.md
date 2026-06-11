---
layout: doc
title: Methodology and saturation assessment
permalink: /methodology/
description: How the depression treatment catalog was assembled with parallel research agents and how saturation was assessed.
---

# Depression Treatments Data: Methodology and Saturation Assessment

This document records how the two depression treatment datasets in this repository were
assembled, so the process can be reproduced and refreshed. It also documents how saturation
(the point at which additional searching stopped yielding new in-scope entries) was assessed.

The approach replicates the structured cataloging method used in the `retina-data` archive
(see `wet_amd_marketed_treatments.csv`), applied to two depression datasets:

1. `branded_depression_treatments.csv`: branded (non-generic, proprietary brand-name)
   medications marketed for a depression indication.
2. `investigational_depression_treatments_phase2plus.csv`: investigational treatments for
   depression at Phase 2 or later that are not yet approved for any depression indication.

Date assembled: 2026-06-08. Counts at assembly: 35 branded products; 112 investigational
candidates across 13 mechanism categories.

## 1. Scope definitions

### Branded marketed dataset

- Included: products with a current or recent proprietary brand name that carry a depression
  indication (major depressive disorder, treatment-resistant depression, adjunctive MDD,
  bipolar I or II depression, postpartum depression, seasonal affective disorder).
- Included regardless of whether a generic now exists, with a `Generic Available` flag so the
  list can be filtered. Discontinued and withdrawn brands are retained and flagged in `Notes`
  for landscape completeness.
- Coverage is global: products marketed by the FDA, EMA, PMDA (Japan), and NMPA (China) are in
  scope, with `Regions Marketed` recorded.
- Excluded: purely generic molecules with no current or recent brand-name product; brands whose
  only indications are non-depression (for example schizophrenia-only or bipolar-mania-only
  antipsychotics such as Abilify Maintena, Abilify Asimtufii, and Lybalvi).

### Investigational dataset (Phase 2 or later)

- Included: drug and biologic candidates whose most advanced clinical phase for a depression
  indication is Phase 2, Phase 2/3, Phase 3, or filed/under review, and that are not yet
  approved for any depression indication anywhere.
- Candidates approved for a non-depression indication but investigational for depression are
  included (for example solriamfetol, ulotaront), with a note.
- Recently discontinued or failed Phase 2+ programs (roughly 2019 onward) are retained and
  clearly flagged in `Development Status` so the landscape shows what has been attempted.
- Excluded: Phase 1 and preclinical programs; device and neuromodulation-only studies (TMS, ECT,
  DBS, tFUS, light therapy); psychotherapy-only and placebo arms; supplements not run as a
  registered drug program; active-comparator uses of already-approved depression drugs.

## 2. Data schema

Branded CSV columns: Company; Brand; Active Ingredient; Drug Class / Mechanism; Depression
Indication; Approval Status & Year; Generic Available; Regions Marketed; Notes; Publications
Page; Medical Information Page. The last two mirror the `retina-data` convention of recording
each manufacturer's scientific publications portal and medical information contact point.

Investigational CSV columns: Mechanism Category; Company; Candidate (Code / Name); Modality /
Active Ingredient; Drug Class / Mechanism; Target Depression Indication; Highest Phase;
Development Status; Key Trial (NCT); Route; Notes; Source URL.

## 3. Process: parallel subagent architecture

Seven research subagents were dispatched in parallel. Each received the same data-integrity
rules (no em dashes; neutral scientific language; every row traceable to a verifiable source;
mark uncertain facts "unconfirmed" rather than guess; use web search to confirm 2025-2026 status
because the assistant knowledge cutoff is January 2026) and a fixed output schema, then returned
pipe-delimited rows plus a coverage log and saturation notes.

Branded dataset (2 agents, segmented to avoid overlap and keep each agent's scope bounded):

- Agent B1: branded antidepressants and novel rapid-acting agents (multimodal and atypical
  antidepressants, SNRIs/SSRIs sold as brand, MAOIs, Auvelity, Spravato, Exxua, ex-US brands).
- Agent B2: branded atypical antipsychotics and neuroactive steroids with a depression
  indication (adjunctive MDD, bipolar depression, postpartum depression).

Investigational dataset (5 agents, four by mechanism class plus one registry sweep):

- Agent I1: serotonergic psychedelics and psychoplastogens.
- Agent I2: glutamatergic (NMDA, AMPA, mGluR) and GABAergic neuroactive steroids.
- Agent I3: kappa-opioid, cholinergic/muscarinic, TAAR1/monoaminergic, and orexin/neuropeptide.
- Agent I4: anti-inflammatory/immunomodulatory, metabolic/mitochondrial, cannabinoid, hormonal,
  and "everything else," plus indication-specific sweeps of bipolar depression, postpartum
  depression, and treatment-resistant depression.
- Agent I5: an independent, registry-driven saturation sweep of ClinicalTrials.gov, deliberately
  organized by condition and phase filters rather than by mechanism, to serve as a completeness
  cross-check against I1 through I4.

### Tools and sources

- ClinicalTrials.gov (via the Clinical Trials MCP connector and the public API/website) for
  candidate enumeration, phase, status, company, and NCT identifiers.
- Web search and page fetches for 2025-2026 regulatory and trial-status updates, company
  pipeline pages, and press releases.
- Regulator and reference sources for the branded dataset: Drugs@FDA labels and approval letters,
  FDA Drug Trials Snapshots, EMA EPAR pages, company medical-information and publications portals,
  and Drugs.com approval-history and generic-availability pages.

### Reproducible registry queries (Agent I5)

The registry sweep ran these query families and read the result sets to deduplicate by molecule:

1. Condition "major depressive disorder", Phase 2 and Phase 3, interventional, drug/biologic.
2. Condition "treatment-resistant depression", Phase 2 and Phase 3.
3. Condition "bipolar depression", Phase 2 and Phase 3.
4. Condition "postpartum depression", Phase 2 and Phase 3.
5. Broad condition "depression", Phase 2 and 3, status Completed, start date from 2023-01-01
   (this captures the mid/late-stage industry pipeline that active-status filters miss because
   trials had already completed).
6. The same indications filtered to Terminated/Suspended/Withdrawn since 2022 (captures recent
   discontinued Phase 2+ programs).
7. Intervention-name lookups for each named candidate to resolve code-to-INN mappings and
   confirm phase and status.

## 4. Merge and deduplication

The four mechanism agents produced richer per-row detail (mechanism, route, status narrative);
the registry sweep produced the most complete deduplicated candidate list. The final
investigational CSV uses the registry sweep as the backbone and enriches each row with the
mechanism, route, and status detail from the mechanism agents where available. Candidates were
deduplicated by molecule (one row per molecule), keeping the most advanced trial as the
representative NCT, except where one molecule is pursued by distinct companies in distinct
formulations (for example arketamine as Perception PCN-101, Otsuka OPC-64005, and Sichuan Purity
PRT042), which are kept as separate rows. Mechanisms that could not be confirmed from public
sources are labeled "unconfirmed" rather than inferred.

## 5. Saturation assessment

Saturation was assessed with two independent methods whose convergence is the stopping signal.

### Method 1: mechanism-class fan-out

Each mechanism agent searched its assigned class by both intervention name and class keyword,
then reported when repeated searches returned only candidates already on its list. Each agent
documented its own edge cases and exclusions.

### Method 2: independent registry sweep with marginal-yield tracking

The registry sweep (Agent I5) is the primary quantitative saturation instrument because it is
organized by condition and phase rather than by mechanism, so it cannot inherit the mechanism
agents' blind spots. New distinct in-scope candidates added per query round were:

- Round 1 (the four core-indication queries): approximately 38 candidates.
- Round 2 (completed and terminated/withdrawn industry trials): approximately 28 new candidates.
  This was the highest-yield supplementary round, because it surfaced mid/late-stage programs
  that active-status filters omit.
- Round 3 (intervention-name and broad industry sweeps): approximately 12 new candidates.
- Round 4 (targeted code-list and a treatment-resistant-depression industry-only confirmation):
  2 to 3 new candidates; the final treatment-resistant-depression industry query returned zero
  new molecules.

The marginal yield fell 38, then 28, then 12, then approximately 0. The stopping criterion was a
query round that returned no new distinct in-scope molecules, reached at round 4.

### Cross-check between the two methods

The registry sweep added a material number of candidates that the mechanism fan-out missed,
including Eli Lilly brenipatide (Phase 3), Seaport SPT-300, Biohaven BHV-7000, Novartis MIJ821
(onfasprodil), Supernus SPN-820, several postpartum-depression neurosteroids (LPCN 1154A,
BRII-296, NORA520), and a set of China-company candidates. This divergence is the key finding:
the mechanism-based fan-out alone had not reached saturation, and the independent registry sweep
was required to approach it. The reverse check also held, because the registry sweep confirmed
the high-profile mechanism-agent candidates (COMP360, navacaprant, seltorexant, osavampator,
and others), so the union of the two methods is more complete than either alone.

### What "saturation" does and does not mean here

- High confidence of near-completeness: industry-sponsored mid-to-late-stage programs (Phase 2b,
  Phase 2/3, Phase 3, and filed) for major depressive disorder, treatment-resistant depression,
  bipolar depression, and postpartum depression. These appear in bounded registry result sets
  that were read in full, and they converged across both methods.
- Moderate confidence: the long tail of academic and investigator-initiated Phase 2/3 repurposing
  trials (statins, SGLT2 inhibitors, anti-inflammatories, supplements run as registered drug
  programs). These are dispersed across many small single-site studies with inconsistent naming,
  so additional examples beyond those listed likely exist.
- Out of scope by design, therefore not part of the saturation claim: Phase 1 and preclinical
  programs, device and neuromodulation studies, and pure active-comparator uses of approved drugs.

## 6. Known limitations and data-quality caveats

- Status currency: trial phase and status change frequently. Several candidates completed pivotal
  trials in 2025 with topline results not yet public at assembly (ulotaront, centanafadine);
  these are marked accordingly.
- Mechanism "unconfirmed" entries: some candidate codes (for example several China-company
  programs, DT120, SP-624, SPN-821, JNJ-89495120, AFA-281) lack a publicly disclosed mechanism
  and are labeled "unconfirmed."
- Boundary indications: anxiety-only, PTSD-only, and social-anxiety programs by otherwise
  relevant companies were excluded (for example Lykos MDMA for PTSD, MM120 GAD program, EMP-01
  R-MDMA for social anxiety), and the exclusion is noted where a company also has a depression
  program.
- Branded brand-versus-generic ambiguity: many listed molecules now have generics; the
  `Generic Available` flag and `Notes` carry the specifics. Edge cases such as Lexapro/Cipralex
  (escitalopram) are included and flagged rather than silently dropped.

## 7. How to reproduce or refresh

1. Re-run the seven-agent dispatch with the same scope definitions and schema (Section 3).
2. Re-run the Agent I5 registry queries (Section 3) and track marginal yield per round until a
   round returns no new in-scope molecule (Section 5).
3. Diff the new registry list against this file's candidate set to find additions and status
   changes; update rows, keeping the "unconfirmed" discipline for unverified facts.
4. Re-validate both CSVs (consistent column counts, no em dashes) before committing.
