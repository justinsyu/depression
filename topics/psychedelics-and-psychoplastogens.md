---
layout: default
title: Psychedelics and psychoplastogens for depression
permalink: /topics/psychedelics-and-psychoplastogens/
description: Serotonergic psychedelics and psychoplastogens in development for depression, given as supervised doses with psychological support.
---

{% assign rows = site.data.treatments | where: "mechanism_slug", "serotonergic-psychedelic-psychoplastogen" %}
{% assign branded = rows | where: "type", "Branded marketed" %}
{% assign invest = rows | where: "type", "Investigational" %}

<section class="hero">
  <h1>Psychedelics and psychoplastogens</h1>
  <p class="lead">Serotonin 5-HT2A receptor agonists given as one or a few supervised doses, usually with psychological support. This is the most active area of late-stage depression research outside the marketed antidepressants, although none is yet approved for a depression indication.</p>
</section>

<section class="summary-grid">
  <div><strong>Treatments</strong><span>{{ rows | size }}</span></div>
  <div><strong>Branded</strong><span>{{ branded | size }}</span></div>
  <div><strong>Investigational</strong><span>{{ invest | size }}</span></div>
</section>

<section>
  <p>Psilocybin programs are the most advanced, with COMPASS Pathways (COMP360) reporting positive Phase 3 results in treatment-resistant depression and Cybin (CYB003) and the Usona Institute in Phase 3 for major depressive disorder. Short-acting agents include the 5-MeO-DMT candidates from GH Research and AtaiBeckley, the LSD candidate MM120, and several DMT programs. Reunion Neuroscience's RE104 targets postpartum depression. Most are designed around a small number of in-clinic dosing sessions rather than daily administration.</p>
  {% include treatment_list.html treatments=rows sort_by="stage" sort_dir="desc" %}
</section>
