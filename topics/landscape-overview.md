---
layout: default
title: The modern depression treatment landscape
permalink: /topics/landscape-overview/
description: How marketed depression therapy and the Phase 2 or later investigational pipeline fit together.
---

{% assign treatments = site.data.treatments %}
{% assign branded = treatments | where: "type", "Branded marketed" %}
{% assign invest = treatments | where: "type", "Investigational" %}

<section class="hero">
  <h1>The modern depression treatment landscape</h1>
  <p class="lead">A short orientation to the archive: what is marketed, what is in late-stage development, and where the activity is concentrated.</p>
</section>

<section class="summary-grid">
  <div><strong>Treatments</strong><span>{{ treatments | size }}</span></div>
  <div><strong>Branded</strong><span>{{ branded | size }}</span></div>
  <div><strong>Investigational</strong><span>{{ invest | size }}</span></div>
  <div><strong>Companies</strong><span>{{ site.data.companies | size }}</span></div>
</section>

<section>
  <p>Marketed therapy for depression remains anchored by monoaminergic antidepressants (the serotonin and norepinephrine reuptake inhibitors, bupropion, and the monoamine oxidase inhibitors) and by adjunctive atypical antipsychotics. Two more recent mechanisms have reached the market: rapid-acting glutamatergic agents (esketamine and the dextromethorphan-bupropion combination) and neuroactive steroids for postpartum depression.</p>
  <p>The investigational pipeline is broader than the marketed set and is concentrated in three areas: serotonergic psychedelics and psychoplastogens, glutamatergic agents, and neuroactive steroids. Several other mechanisms are represented at smaller scale, including kappa-opioid antagonists (which have had late-stage setbacks), orexin antagonism, TAAR1 agonism, and anti-inflammatory and metabolic strategies. About 30 candidates are in Phase 3.</p>
  <p>Use the mechanism and indication topics for a class-by-class or population-by-population view, or the infographics for the distributions by stage, mechanism, company, and indication.</p>
</section>

<section>
  <ul class="document-list">
    <li><a class="topic-card-link" href="{{ '/topics/' | relative_url }}"><span class="topic-card-title">All topics</span><span class="topic-card-description">Mechanism and indication entry points.</span></a></li>
    <li><a class="topic-card-link" href="{{ '/infographics/' | relative_url }}"><span class="topic-card-title">Infographics</span><span class="topic-card-description">Distributions by stage, mechanism, company, and indication.</span></a></li>
    <li><a class="topic-card-link" href="{{ '/treatments/' | relative_url }}"><span class="topic-card-title">All treatments</span><span class="topic-card-description">The complete sortable table.</span></a></li>
  </ul>
</section>
