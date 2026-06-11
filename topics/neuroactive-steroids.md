---
layout: default
title: GABAergic neuroactive steroids
permalink: /topics/neuroactive-steroids/
description: GABA-A positive allosteric modulators for depression, the class that produced the first postpartum-specific treatments.
---

{% assign rows = site.data.treatments | where: "mechanism_slug", "gabaergic-neuroactive-steroid" %}
{% assign branded = rows | where: "type", "Branded marketed" %}
{% assign invest = rows | where: "type", "Investigational" %}

<section class="hero">
  <h1>GABAergic neuroactive steroids</h1>
  <p class="lead">Neuroactive steroids that act as positive allosteric modulators of the GABA-A receptor. This class produced the first treatments developed specifically for postpartum depression.</p>
</section>

<section class="summary-grid">
  <div><strong>Treatments</strong><span>{{ rows | size }}</span></div>
  <div><strong>Branded</strong><span>{{ branded | size }}</span></div>
  <div><strong>Investigational</strong><span>{{ invest | size }}</span></div>
</section>

<section>
  <p>The marketed agents are intravenous brexanolone (Zulresso), whose approval was later withdrawn for business reasons, and oral zuranolone (Zurzuvae), approved for postpartum depression after its major depressive disorder application received a Complete Response Letter. The investigational pipeline is concentrated in postpartum depression, with oral and long-acting neurosteroids (LPCN 1154A, BRII-296, NORA520, MI078, KH607); the major depressive disorder candidate PRAX-114 was discontinued after a failed Phase 2/3 trial.</p>
  {% include treatment_list.html treatments=rows sort_by="stage" sort_dir="desc" %}
</section>
