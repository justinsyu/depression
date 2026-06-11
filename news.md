---
layout: default
title: News
permalink: /news/
description: A curated timeline of key depression-treatment events, including approvals, trial readouts, discontinuations, and acquisitions, derived from the archive.
---

{% assign items = site.data.news | sort: "date" | reverse %}

<section class="hero">
  <h1>News</h1>
  <p class="lead">A curated timeline of key events for the treatments in this archive: approvals, trial readouts, discontinuations, withdrawals, and acquisitions. Each item links to a source. Dates are the reported event date; re-verify against the source.</p>
</section>

<section class="summary-grid" aria-label="News summary">
  <div><strong>Events</strong><span>{{ items | size }}</span></div>
  <div><strong>Most recent</strong><span>{{ items[0].date }}</span></div>
</section>

<section>
  <ul class="document-list document-rows">
    {% for n in items %}
      {% assign prof = site.data.companies | where: "slug", n.company_slug | first %}
      <li style="--row-primary: {{ prof.primary | default: '#06254a' }};">
        <a class="document-row-link" href="{{ n.url }}" target="_blank" rel="noopener">
          <span class="document-row-chip">{{ prof.code | default: 'NEWS' }}</span>
          <span class="document-row-body">
            <span class="document-row-title">{{ n.title }}</span>
            <span class="document-row-meta">
              <span class="document-row-sponsor">{{ n.company }}</span>
              <span>{{ n.category }}</span>
            </span>
            <span class="document-row-summary">{{ n.summary }}</span>
          </span>
          <span class="document-row-year">{{ n.date }}</span>
        </a>
      </li>
    {% endfor %}
  </ul>
</section>
