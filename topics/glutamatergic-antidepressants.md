---
layout: default
title: Glutamatergic antidepressants
permalink: /topics/glutamatergic-antidepressants/
description: NMDA and AMPA receptor agents for depression, including the two marketed rapid-acting treatments and the investigational pipeline.
---

{% assign rows = site.data.treatments | where_exp: "t", "t.mechanism_category contains 'Glutamatergic'" %}
{% assign branded = rows | where: "type", "Branded marketed" %}
{% assign invest = rows | where: "type", "Investigational" %}

<section class="hero">
  <h1>Glutamatergic antidepressants</h1>
  <p class="lead">Agents acting on the NMDA or AMPA glutamate receptors. This class includes the two marketed rapid-acting treatments for depression alongside the deepest single mechanism area in the investigational pipeline.</p>
</section>

<section class="summary-grid">
  <div><strong>Treatments</strong><span>{{ rows | size }}</span></div>
  <div><strong>Branded</strong><span>{{ branded | size }}</span></div>
  <div><strong>Investigational</strong><span>{{ invest | size }}</span></div>
</section>

<section>
  <p>The marketed rapid-acting agents are esketamine (Spravato), an intranasal NMDA antagonist, and the dextromethorphan-bupropion combination (Auvelity). The most advanced investigational candidate is the AMPA receptor potentiator osavampator (Neurocrine), in Phase 3. NMDA-targeted candidates span oral antagonists (blixeprodil), receptor modulators (zelquistinel, apimostinel), several arketamine formulations, and academic nitrous oxide trials. The class also has a notable record of late-stage attrition, including rapastinel and esmethadone (REL-1017).</p>
  {% include treatment_list.html treatments=rows sort_by="stage" sort_dir="desc" %}
</section>
