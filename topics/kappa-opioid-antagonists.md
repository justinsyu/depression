---
layout: default
title: Kappa-opioid antagonists for depression
permalink: /topics/kappa-opioid-antagonists/
description: Kappa opioid receptor antagonists studied for depression and anhedonia, a class with prominent late-stage setbacks.
---

{% assign rows = site.data.treatments | where: "mechanism_slug", "kappa-opioid-opioid-system" %}
{% assign branded = rows | where: "type", "Branded marketed" %}
{% assign invest = rows | where: "type", "Investigational" %}

<section class="hero">
  <h1>Kappa-opioid antagonists</h1>
  <p class="lead">Kappa opioid receptor (KOR) antagonists were pursued as a mechanism for anhedonia and depression. The class has had prominent late-stage setbacks rather than approvals.</p>
</section>

<section class="summary-grid">
  <div><strong>Treatments</strong><span>{{ rows | size }}</span></div>
  <div><strong>Branded</strong><span>{{ branded | size }}</span></div>
  <div><strong>Investigational</strong><span>{{ invest | size }}</span></div>
</section>

<section>
  <p>Johnson & Johnson discontinued aticaprant in 2025 after its Phase 3 VENTURA program showed insufficient efficacy, and Neumora's navacaprant missed the primary endpoint of its first Phase 3 trial (KOASTAL-1), with additional pivotal trials reading out. AbbVie's icalcaprant remains in Phase 2 for bipolar and major depression. The group also includes other opioid-system agents such as the tianeptine-based TNX-601 and withdrawn nociceptin and buprenorphine programs.</p>
  {% include treatment_list.html treatments=rows sort_by="stage" sort_dir="desc" %}
</section>
