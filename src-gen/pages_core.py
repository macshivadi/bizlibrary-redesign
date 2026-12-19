"""Core & Conversion pages (5): index, demo, pricing, why-bizlibrary, contact."""
from layout import render_page, proof_rail, closing_cta, logo_bar, g2_badges


def build_core_pages():
    pages = {}

    # 1. HOMEPAGE (index.html)
    home_body = f'''
<section class="hero">
  <div class="wrap">
    <div class="eyebrow">The Modern Workplace Learning Platform</div>
    <h1>One platform to reduce risk, ramp faster, and build leaders.</h1>
    <p class="sub">Bring 13,000+ micro-learning courses, AI roleplay practice, and enterprise analytics together in one system your whole team will actually use.</p>
    <div class="cta-row">
      <a class="btn lg" href="demo.html">Request a Demo</a>
      <a class="quiet" href="products/bizready.html">See BizReady in action <span class="arrow">→</span></a>
    </div>
    <div class="trust-strip">
      <b>G2 Leader, Enterprise · Fall 2026</b>
      <span class="dot"></span>
      <span>Dedicated Client Experience Manager for every client</span>
    </div>

    <div class="stage-outer">
      <div class="stage-window">
        <div class="stage-chrome">
          <div class="chrome-lights"><i></i><i></i><i></i></div>
          <div class="chrome-url">app.bizlibrary.com/team-readiness</div>
          <div style="width:44px"></div>
        </div>
        <div class="app-shell">
          <aside class="app-side">
            <div class="sl"><img src="assets/bzl-wordmark.svg" alt="BizLibrary"></div>
            <div class="sitem on"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/></svg>Team Readiness</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><path d="M4 5a2 2 0 0 1 2-2h13v18H6a2 2 0 0 1-2-2z"/><path d="M8 7h7"/></svg>Learning Paths</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="M10 9l5 2.5-5 2.5z"/></svg>Content Library</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/></svg>BizReady</div>
            <div class="grp">MANAGE</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 4.5a3.2 3.2 0 0 1 0 7"/></svg>People</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 4.5-3.2 7.8-8 9-4.8-1.2-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>Compliance</div>
            <div class="sitem"><svg viewBox="0 0 24 24"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>Reports</div>
            <div class="me"><div class="av">SM</div><div>Sarah M.<br><span style="color:var(--muted);font-size:11px;font-weight:500">HR Director</span></div></div>
          </aside>
          <div class="app-main">
            <div class="mtop">
              <div>
                <h3>Team Readiness</h3>
                <div class="d">All teams · Q4 2026 · 248 learners</div>
              </div>
              <div class="seg"><span class="on">Overview</span><span>By role</span><span>By location</span></div>
            </div>
            <div class="app-grid">
              <div>
                <div class="kpis">
                  <div class="kpi"><div class="l">Required training complete</div><div class="v">96%</div><div class="t">↑ 4 pts vs last quarter</div></div>
                  <div class="kpi"><div class="l">Active learning paths</div><div class="v">38</div><div class="t">12 roles covered</div></div>
                  <div class="kpi"><div class="l">Overdue assignments</div><div class="v">7</div><div class="t">↓ from 21</div></div>
                </div>
                <div class="app-panel">
                  <div class="ph"><b>Active learning paths</b><a href="products/bizlms.html"><span>View platform →</span></a></div>
                  <div class="prow"><div><div class="n">New Manager Foundations</div><div class="s">Leadership · 42 learners</div></div><div class="bar"><i style="width:88%"></i></div><div class="pct">88%</div><div class="st">On track</div></div>
                  <div class="prow"><div><div class="n">Annual Workplace Compliance</div><div class="s">Compliance · 248 learners</div></div><div class="bar"><i style="width:97%"></i></div><div class="pct">97%</div><div class="st">On track</div></div>
                  <div class="prow"><div><div class="n">Enterprise Discovery &amp; Value</div><div class="s">Sales · 36 learners</div></div><div class="bar"><i style="width:84%"></i></div><div class="pct">84%</div><div class="st">On track</div></div>
                  <div class="prow"><div><div class="n">Day-1 Onboarding Track</div><div class="s">All hires · 19 learners</div></div><div class="bar"><i style="width:92%"></i></div><div class="pct">92%</div><div class="st">On track</div></div>
                </div>
              </div>
              <div>
                <div class="score-card">
                  <div class="l">BizReady · Readiness Score</div>
                  <div class="ring">
                    <svg width="84" height="84" viewBox="0 0 96 96" aria-hidden="true"><circle cx="48" cy="48" r="40" stroke="rgba(218,228,231,.18)" stroke-width="8" fill="none"/><circle cx="48" cy="48" r="40" stroke="#00AB3F" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="211 251" transform="rotate(-90 48 48)"/><text x="48" y="55" text-anchor="middle" fill="#fff" font-family="Catamaran" font-weight="800" font-size="26">84</text></svg>
                    <div class="cap">Performance Coaching<br><b>Ready</b> · 3 of 4 scenarios passed</div>
                  </div>
                  <div class="sk">
                    <div class="skr"><span>Empathy &amp; clarity</span><span style="color:#fff">94%</span><div class="bar"><i style="width:94%"></i></div></div>
                    <div class="skr"><span>Policy alignment</span><span style="color:#fff">91%</span><div class="bar"><i style="width:91%"></i></div></div>
                    <div class="skr"><span>Next-step clarity</span><span style="color:#fff">78%</span><div class="bar"><i style="width:78%"></i></div></div>
                  </div>
                </div>
                <div class="chart-card">
                  <div class="ph2"><b>Skill gap by role</b><span>Target 85%</span></div>
                  <svg width="100%" height="110" viewBox="0 0 262 124" style="margin-top:6px" aria-hidden="true">
                    <line x1="0" y1="100" x2="262" y2="100" stroke="#DAE4E7"/>
                    <line x1="0" y1="28" x2="262" y2="28" stroke="#00AB3F" stroke-dasharray="3 4" opacity=".7"/>
                    <rect x="14" y="34" width="30" height="66" rx="4" fill="#1C4A53"/>
                    <rect x="66" y="46" width="30" height="54" rx="4" fill="#1C4A53"/>
                    <rect x="118" y="24" width="30" height="76" rx="4" fill="#00AB3F"/>
                    <rect x="170" y="54" width="30" height="46" rx="4" fill="#1C4A53"/>
                    <rect x="222" y="38" width="30" height="62" rx="4" fill="#1C4A53"/>
                    <g font-family="Open Sans" font-size="10" fill="#5C708A" text-anchor="middle"><text x="29" y="117">Mgr</text><text x="81" y="117">Sales</text><text x="133" y="117">HR</text><text x="185" y="117">Ops</text><text x="237" y="117">Lead</text></g>
                  </svg>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

{proof_rail(
    [("13,000<em>+</em>", "Curated courses"), ("500<em>+</em>", "Job roles mapped"), ("1,500<em>+</em>", "Workplace skills")],
    "We went from tracking compliance in spreadsheets to having everything automated. I pulled an audit report in 30 seconds.",
    "Michelle M. · Director of Training &amp; Development"
)}

{logo_bar("", "Trusted by teams at")}

<section class="section">
  <div class="wrap">
    <div class="ch-head">
      <div>
        <div class="eyebrow">01 · Curated Content Library</div>
        <h2>Training employees actually complete.</h2>
      </div>
      <div>
        <p>13,000+ expert-authored micro-learning courses across compliance, leadership, safety, and workplace skills—refreshed often, so your content never feels dated.</p>
        <a class="link" href="products/content-libraries.html">Browse the content library →</a>
      </div>
    </div>

    <div class="lib-box" data-filter-group>
      <div class="lib-top">
        <div class="pill-tabs">
          <button type="button" class="pill-tab on" data-filter-tab="all">All</button>
          <button type="button" class="pill-tab" data-filter-tab="leadership">Leadership</button>
          <button type="button" class="pill-tab" data-filter-tab="compliance">Compliance</button>
          <button type="button" class="pill-tab" data-filter-tab="hr">HR</button>
          <button type="button" class="pill-tab" data-filter-tab="sales">Sales</button>
        </div>
        <div class="lib-search">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#8AA0AA" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
          <input type="search" placeholder="Filter featured courses..." aria-label="Filter featured courses" data-filter-search>
        </div>
      </div>
      <div class="lessons-grid">
        <div class="lesson-card" data-filter-item data-category="leadership">
          <div class="lesson-thumb" style="background:var(--mint)"><span class="cat" style="color:var(--green)">Leadership</span><div class="tt" style="color:var(--teal)">Coaching for<br>Performance</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">New Manager Series · Lesson 2 of 6</div><div class="row"><span class="fmt">Micro-video</span><span class="pill">5 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="compliance">
          <div class="lesson-thumb" style="background:var(--teal)"><span class="cat" style="color:#7FE0A3">Compliance</span><div class="tt" style="color:#fff">Preventing<br>Workplace Harassment</div><div class="play" style="background:#fff"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#1C4A53"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Annual Compliance · Required</div><div class="row"><span class="fmt">Micro-video + quiz</span><span class="pill">7 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="hr">
          <div class="lesson-thumb" style="background:var(--mint2)"><span class="cat" style="color:var(--teal)">HR</span><div class="tt" style="color:var(--teal)">Difficult<br>Conversations</div><div class="play" style="background:var(--teal)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#fff"/></svg></div></div>
          <div class="lesson-meta"><div class="series">People Leadership · Lesson 4</div><div class="row"><span class="fmt">Micro-video</span><span class="pill">6 min</span></div></div>
        </div>
        <div class="lesson-card" data-filter-item data-category="sales">
          <div class="lesson-thumb" style="background:var(--midnight)"><span class="cat" style="color:#7FE0A3">Sales</span><div class="tt" style="color:#fff">Handling Price<br>Objections</div><div class="play" style="background:var(--sig)"><svg width="10" height="12" viewBox="0 0 10 12"><path d="M0 0l10 6-10 6z" fill="#0B2A1A"/></svg></div></div>
          <div class="lesson-meta"><div class="series">Sales Enablement · Lesson 3</div><div class="row"><span class="fmt">Micro-video + practice</span><span class="pill">5 min</span></div></div>
        </div>
      </div>
      <div class="lib-foot">
        <span data-filter-count>Showing 4 of 4 featured items</span>
        <span>Available in SCORM 1.2 · AICC · xAPI · Content API v1.1</span>
      </div>
    </div>
  </div>
</section>

<section class="section dark">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow on-dark">02 · BizReady AI Roleplay</div>
        <h2>Practice the conversation before it happens.</h2>
        <p>Learners rehearse real workplace conversations with an AI persona grounded in your company playbooks, then get instant, objective coaching and a readiness score.</p>
        <div class="cta-row left">
          <a class="btn lg" href="products/bizready.html#roleplay-studio">Try the 60-Second Roleplay</a>
          <a class="quiet white" href="products/bizready.html">Explore BizReady <span class="arrow">→</span></a>
        </div>
      </div>
      <div class="code-card" style="background:#122A34">
        <div class="h"><span style="color:#fff;font-weight:600">BizReady · Performance Coaching</span><span class="ok">Readiness 86/100</span></div>
        <div style="padding:20px;display:flex;flex-direction:column;gap:12px">
          <div class="bub ai" style="max-width:100%"><span class="who">Maya Chen · AI Persona</span>Honestly, I felt blindsided in the team meeting. Nobody told me the account was moving.</div>
          <div class="bub me" style="max-width:100%"><span class="who">You · Learner</span>I hear you, Maya. I should have told you directly before the meeting—can we walk through what happened?</div>
          <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;padding-top:8px;border-top:1px solid var(--line-dark);font-family:var(--mono);font-size:11.5px;color:#DAE4E7">
            <div><span style="color:#7FE0A3;display:block;font-weight:700">94%</span>Empathy</div>
            <div><span style="color:#7FE0A3;display:block;font-weight:700">88%</span>Ownership</div>
            <div><span style="color:#7FE0A3;display:block;font-weight:700">Passed</span>Policy Check</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow">03 · Open Enterprise APIs</div>
        <h2>Built to fit your learning and identity stack.</h2>
        <p>Sync licensed courses into any LMS via Content API v1.1 and automate Users, Groups, and Training History with SCIM API v1.2—no manual exports.</p>
        <div class="mini-apis">
          <div class="mini-api"><b>Content API v1.1</b><span>Catalog search, metadata sync, and secure SCORM/xAPI launch tokens.</span></div>
          <div class="mini-api"><b>SCIM API v1.2</b><span>Automated Users, Groups, and learner Training History queries.</span></div>
        </div>
        <a class="link" href="developers/index.html">Explore the Developers portal →</a>
      </div>
      <div class="code-card">
        <div class="h"><span class="get">GET</span><span class="m">/{{billing_id}}/courses?size=2</span><span class="ok">200 OK</span></div>
        <pre><span class="c">{{</span>
  <span class="k">"data"</span>: [
    <span class="c">{{</span>
      <span class="k">"type"</span>: <span class="s">"courses"</span>,
      <span class="k">"id"</span>: <span class="s">"SVL_100000"</span>,
      <span class="k">"attributes"</span>: <span class="c">{{</span>
        <span class="k">"code"</span>: <span class="s">"SVL_100000"</span>,
        <span class="k">"title"</span>: <span class="s">"Coaching for Performance"</span>,
        <span class="k">"content_type"</span>: <span class="s">"Video Lesson"</span>,
        <span class="k">"duration"</span>: <span class="n">5</span>
      <span class="c">}}</span>
    <span class="c">}}</span>
  ]
<span class="c">}}</span></pre>
      </div>
    </div>
  </div>
</section>

<section class="section trust-band">
  <div class="wrap trust-split">
    <div>
      <div class="eyebrow">Proof you can check</div>
      <h2>Recognized by the teams who use learning platforms every day.</h2>
      <p>BizLibrary is reviewed by HR and L&amp;D leaders on G2, and every client is paired with a Dedicated Client Experience Manager.</p>
      <a class="link" href="customers/index.html">Read customer outcomes →</a>
    </div>
    {g2_badges("")}
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="sec-center">
      <div class="eyebrow">Built for your priorities</div>
      <h2>Proven across use cases and industries.</h2>
      <p>Start with the outcome that matters most this quarter—and expand on one unified platform.</p>
    </div>
    <div class="card-grid">
      <div class="card">
        <span class="tag">Use Case</span>
        <h3>Compliance &amp; Risk</h3>
        <p>Automate annual renewals, role-based assignments, and 30-second audit reporting across every location.</p>
        <a class="card-link" href="solutions/compliance.html">Explore Compliance →</a>
      </div>
      <div class="card">
        <span class="tag">Use Case</span>
        <h3>Leadership Development</h3>
        <p>Pair short micro-lessons with BizReady AI roleplay so new managers practice tough conversations safely.</p>
        <a class="card-link" href="solutions/leadership.html">Explore Leadership →</a>
      </div>
      <div class="card">
        <span class="tag">Industry</span>
        <h3>Manufacturing &amp; Frontline</h3>
        <p>Shift-friendly 5-minute safety, OSHA, and supervisor coaching built for plants and distributed teams.</p>
        <a class="card-link" href="industries/manufacturing.html">Explore Manufacturing →</a>
      </div>
    </div>
  </div>
</section>

{closing_cta("")}
'''
    pages["index.html"] = render_page(
        title="BizLibrary — Modern Workplace Learning, AI Roleplay & Enterprise APIs",
        description="One platform to reduce risk, ramp faster, and build leaders with 13,000+ courses, BizReady AI roleplay, and open Content & SCIM 2.0 APIs.",
        prefix="",
        active="platform",
        body_html=home_body,
    )

    # 2. REQUEST A DEMO (demo.html)
    demo_body = f'''
<section class="section canvas" style="padding-top:64px">
  <div class="wrap">
    <div class="demo-split">
      <div>
        <div class="eyebrow">Request a Personalized Demo</div>
        <h1 style="font-size:clamp(34px,4vw,52px);font-weight:800;margin-top:14px">See BizLibrary built around your team.</h1>
        <p style="font-size:17.5px;margin-top:18px;color:var(--ink)">No generic slide deck. In 20 minutes, we walk through your compliance workflows, show a live BizReady roleplay using your scenario, and answer technical questions on Content API and SCIM 2.0.</p>

        <div style="margin-top:26px;display:flex;flex-wrap:wrap;gap:10px">
          <span class="badge">G2 Leader, Enterprise · Fall 2026</span>
          <span class="badge">Dedicated Client Experience Manager</span>
        </div>

        {g2_badges("", "Rated by customers on G2", "compact")}

        <h3 style="font-size:22px;margin-top:34px">What happens in your 20-minute demo</h3>
        <ul class="timeline">
          <li><b>01 · Align on your priority (5 min)</b><span>Share your learner count, key compliance or ramp goals, and current HRIS/LMS stack.</span></li>
          <li><b>02 · Live platform &amp; BizReady walkthrough (10 min)</b><span>See automated assignments, 30-second audit reports, and a live AI roleplay scored against a real rubric.</span></li>
          <li><b>03 · Rollout &amp; licensing plan (5 min)</b><span>Leave with a clear implementation timeline, API integration path if needed, and tailored seat options.</span></li>
        </ul>
      </div>

      <div class="form-card">
        <form data-interactive-form="demo-confirm">
          <h2 style="font-size:28px;margin-bottom:6px">Book your walkthrough</h2>
          <p style="font-size:14px;color:var(--muted);margin-bottom:22px">We respond within one business day—no auto-dialers, no spam.</p>
          <div class="form-grid">
            <div class="field"><label for="d-name">Full name</label><input id="d-name" name="name" type="text" placeholder="Jordan Taylor" required></div>
            <div class="field"><label for="d-email">Work email</label><input id="d-email" name="email" type="email" placeholder="jordan@company.com" required></div>
          </div>
          <div class="form-grid">
            <div class="field"><label for="d-company">Company</label><input id="d-company" name="company" type="text" placeholder="Acme Manufacturing" required></div>
            <div class="field">
              <label for="d-size">Team size</label>
              <select id="d-size" name="size">
                <option value="100-249">100 – 249 learners</option>
                <option value="250-999" selected>250 – 999 learners</option>
                <option value="1000-2499">1,000 – 2,499 learners</option>
                <option value="2500+">2,500+ learners</option>
              </select>
            </div>
          </div>
          <div class="field">
            <label for="d-focus">Primary focus</label>
            <select id="d-focus" name="focus">
              <option>Full Platform (BizLMS + Content + BizReady)</option>
              <option>BizReady AI Roleplay Pilot</option>
              <option>Content API v1.1 / SCIM 2.0 Integration</option>
              <option>Compliance &amp; Audit Automation</option>
              <option>Leadership &amp; Manager Coaching</option>
            </select>
          </div>
          <div class="field"><label for="d-notes">Anything specific you want to see? (optional)</label><textarea id="d-notes" name="notes" placeholder="e.g., Syncing courses into our existing LMS, or OSHA training for 4 plants"></textarea></div>
          <button type="submit" class="btn lg" style="width:100%">Request a Demo</button>
        </form>
        <div id="demo-confirm" class="form-success" role="status">
          <h3>Demo request received</h3>
          <p data-confirm-msg></p>
          <div style="margin-top:18px;display:flex;gap:12px;flex-wrap:wrap">
            <a class="btn sm" href="products/bizready.html#roleplay-studio">Try BizReady while you wait</a>
            <a class="btn sm ghost-light" href="developers/index.html">Explore API Docs</a>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

{logo_bar("", "Trusted by teams at")}

{proof_rail(
    [("13,000<em>+</em>", "Curated courses"), ("30 sec", "Audit report pull"), ("1:1", "Dedicated CXM")],
    "We went from tracking compliance in spreadsheets to having everything automated. I pulled an audit report in 30 seconds.",
    "Michelle M. · Director of Training &amp; Development"
)}
'''
    pages["demo.html"] = render_page(
        title="Request a Demo — BizLibrary",
        description="Schedule a 20-minute personalized BizLibrary walkthrough covering BizLMS, BizReady AI roleplay, Content Libraries, and enterprise APIs.",
        prefix="",
        active="",
        body_html=demo_body,
    )

    # 3. PRICING (pricing.html)
    pricing_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">Transparent Enterprise Packaging</div>
    <h1>Simple tiers, tailored to your learner count.</h1>
    <p class="sub">Every plan includes unlimited access to curated micro-learning, hands-on onboarding, and a clear path to add BizReady AI roleplay or open APIs as you grow.</p>
  </div>
</section>

<section class="section" style="padding-top:20px">
  <div class="wrap">
    <div class="estimator">
      <div>
        <div class="eyebrow">Team-Size Estimator</div>
        <div class="est-val" data-est-seats style="margin-top:8px">500 learners</div>
        <input type="range" min="50" max="2500" step="50" value="500" aria-label="Estimated learner count" data-est-range>
        <div style="display:flex;justify-content:space-between;font-size:12px;color:var(--muted);margin-top:6px">
          <span>50</span><span>500</span><span>1,000</span><span>2,500+</span>
        </div>
      </div>
      <div class="est-rec">
        <div class="lbl">Suggested Package</div>
        <h4 data-est-tier>Recommended: Pro with BizReady</h4>
        <p data-est-desc>Adds BizReady AI roleplay practice, BizSkills role mapping, and quarterly readiness reviews.</p>
        <div style="margin-top:16px"><a class="btn sm" href="demo.html">Get a tailored seat quote</a></div>
      </div>
    </div>

    <div class="card-grid">
      <div class="card">
        <span class="tag">Core Learning</span>
        <h3>Essentials</h3>
        <p>Everything growing organizations need to automate compliance and launch modern micro-learning fast.</p>
        <ul class="check-list">
          <li>13,000+ curated micro-learning courses</li>
          <li>BizLMS with automated assignments &amp; reminders</li>
          <li>30-second compliance &amp; audit reporting</li>
          <li>Guided implementation &amp; live client support</li>
        </ul>
        <div style="margin-top:28px"><a class="btn ghost-light" style="width:100%" href="demo.html">Request Essentials Quote</a></div>
      </div>

      <div class="card featured">
        <span class="tag">Most Popular</span>
        <h3>Pro + BizReady</h3>
        <p>Combine curated learning with AI roleplay practice and role-based skills mapping so teams prove readiness.</p>
        <ul class="check-list">
          <li>Everything in Essentials</li>
          <li>BizReady AI roleplay grounded in your playbooks</li>
          <li>BizSkills (1,500+ skills across 500+ roles)</li>
          <li>BizAI learning path recommendations</li>
          <li>Dedicated Client Experience Manager</li>
        </ul>
        <div style="margin-top:28px"><a class="btn" style="width:100%" href="demo.html">Request Pro Quote</a></div>
      </div>

      <div class="card">
        <span class="tag">Multi-System Scale</span>
        <h3>Enterprise</h3>
        <p>Built for complex organizations integrating BizLibrary into existing LMS, HRIS, and identity infrastructure.</p>
        <ul class="check-list">
          <li>Everything in Pro + BizReady</li>
          <li>Content API v1.1 (catalog sync &amp; secure launch)</li>
          <li>SCIM API v1.2 (Users, Groups &amp; Training History)</li>
          <li>Multi-audience branding &amp; governance</li>
          <li>Solutions Engineering &amp; executive QBRs</li>
        </ul>
        <div style="margin-top:28px"><a class="btn ghost-light" style="width:100%" href="demo.html">Talk to Enterprise Sales</a></div>
      </div>
    </div>
  </div>
</section>

{closing_cta("", heading="Get a clean quote with zero surprises.", sub="Share your seat count and goals—we'll send a clear licensing breakdown after a brief walkthrough.")}
'''
    pages["pricing.html"] = render_page(
        title="Pricing & Enterprise Plans — BizLibrary",
        description="Compare BizLibrary Essentials, Pro with BizReady AI roleplay, and Enterprise plans with Content API v1.1 and SCIM 2.0.",
        prefix="",
        active="pricing",
        body_html=pricing_body,
    )

    # 4. WHY BIZLIBRARY (why-bizlibrary.html)
    why_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">Why BizLibrary</div>
    <h1>Substance, service, and measurable readiness.</h1>
    <p class="sub">Organizations choose BizLibrary when they want a learning partner that actually ships outcomes—combining curated micro-learning, AI practice, open APIs, and real human partnership.</p>
    <div class="cta-row">
      <a class="btn lg" href="demo.html">Request a Demo</a>
      <a class="quiet" href="customers/index.html">Read customer outcomes <span class="arrow">→</span></a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="steps-grid">
      <div class="step">
        <div class="n">01 · CONTENT QUALITY</div>
        <h3>Curated for completion</h3>
        <p>Short, practical micro-video lessons across 13,000+ titles—kept current so compliance, safety, and leadership training stay engaging year after year.</p>
      </div>
      <div class="step">
        <div class="n">02 · PRACTICE, NOT JUST VIEWS</div>
        <h3>BizReady closes the gap</h3>
        <p>Watching a video is step one. BizReady lets managers and reps rehearse tough conversations against your own playbooks before they go live.</p>
      </div>
      <div class="step">
        <div class="n">03 · REAL PARTNERSHIP</div>
        <h3>A Dedicated CXM for every client</h3>
        <p>Every BizLibrary organization gets a Dedicated Client Experience Manager who helps design launch plans, map roles, and prove executive ROI.</p>
      </div>
    </div>
  </div>
</section>

<section class="section canvas">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="eyebrow">Open Architecture</div>
        <h2>Works as your LMS—or powers the LMS you already love.</h2>
        <p>Already invested in Workday, Cornerstone, SuccessFactors, or an internal portal? Our Content API v1.1 and SCIM API v1.2 integrate cleanly alongside your enterprise stack.</p>
        <a class="link" href="developers/index.html">Inspect live API specs →</a>
      </div>
      <div class="card">
        <span class="tag">Verified Standards</span>
        <h3>Enterprise-ready from day one</h3>
        <ul class="check-list">
          <li>SCORM 1.2, AICC, and xAPI content delivery</li>
          <li>Content API v1.1 with JSON:API catalog search &amp; launch</li>
          <li>SCIM 2.0 (RFC 7644) for Users, Groups, and Training History</li>
          <li>API Key (x-api-key) and OAuth 2.0 authentication</li>
          <li>G2 Leader, Enterprise · Fall 2026</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section trust-band">
  <div class="wrap trust-split">
    <div>
      <div class="eyebrow">Proof you can check</div>
      <h2>Recognized on G2 by learning leaders.</h2>
      <p>Independent reviews from HR and L&amp;D teams back up the substance: curated content, practical AI practice, and a partner that stays with you after launch.</p>
      <a class="link" href="customers/index.html">Read customer outcomes →</a>
    </div>
    {g2_badges("")}
  </div>
</section>

{closing_cta("")}
'''
    pages["why-bizlibrary.html"] = render_page(
        title="Why BizLibrary — Curated Learning, BizReady & Dedicated Partnership",
        description="Discover why enterprise L&D teams choose BizLibrary: 13,000+ curated courses, BizReady AI roleplay, Dedicated Client Experience Managers, and open APIs.",
        prefix="",
        active="",
        body_html=why_body,
    )

    # 5. CONTACT (contact.html)
    contact_body = f'''
<section class="hero compact">
  <div class="wrap">
    <div class="eyebrow">Contact BizLibrary</div>
    <h1>Reach the right team on the first try.</h1>
    <p class="sub">Whether you are evaluating BizLibrary, need help with an active account, or want API credentials for your engineering team, we route you straight to a specialist.</p>
  </div>
</section>

<section class="section" style="padding-top:16px">
  <div class="wrap">
    <div class="card-grid" style="margin-bottom:56px">
      <div class="card">
        <span class="tag">New Customers</span>
        <h3>Sales &amp; Demos</h3>
        <p>Explore licensing, BizReady pilots, and tailored platform demos for your organization.</p>
        <a class="card-link" href="demo.html">Schedule a 20-minute demo →</a>
      </div>
      <div class="card" id="support">
        <span class="tag">Existing Clients</span>
        <h3>Client Support &amp; Sign In</h3>
        <p>Need help with your BizLMS portal, learner access, or Client Experience Manager? Use the routing form below or sign in to your organization's portal.</p>
        <a class="card-link" href="#contact-form">Message Client Support →</a>
      </div>
      <div class="card">
        <span class="tag">Engineering &amp; Partners</span>
        <h3>API &amp; Integration Inquiries</h3>
        <p>Request your Billing ID and API Key for Content API v1.1 or SCIM API v1.2, or join the BizReady API early-access list.</p>
        <a class="card-link" href="developers/index.html">Visit Developers Portal →</a>
      </div>
    </div>

    <div class="demo-split" id="contact-form">
      <div>
        <div class="eyebrow">Direct Message</div>
        <h2 style="font-size:38px;margin-top:12px">Send a note to our team.</h2>
        <p style="font-size:16.5px;margin-top:14px;color:var(--ink)">Pick the right routing queue and we will reply within one business day.</p>
        <ul class="check-list" style="margin-top:24px">
          <li>Headquarters: St. Louis, Missouri (serving clients nationwide &amp; globally)</li>
          <li>Dedicated Client Experience Manager assigned to every client</li>
          <li>Solutions Engineering support for Content API &amp; SCIM 2.0</li>
        </ul>
      </div>
      <div class="form-card">
        <form data-interactive-form="contact-confirm">
          <div class="form-grid">
            <div class="field"><label for="c-name">Full name</label><input id="c-name" name="name" type="text" placeholder="Alex Morgan" required></div>
            <div class="field"><label for="c-email">Work email</label><input id="c-email" name="email" type="email" placeholder="alex@company.com" required></div>
          </div>
          <div class="field">
            <label for="c-queue">Department</label>
            <select id="c-queue" name="queue">
              <option>Sales &amp; Product Demo</option>
              <option>Client Support &amp; Portal Access</option>
              <option>API / Developer Access (Content API &amp; SCIM 2.0)</option>
              <option>Partnerships &amp; Press</option>
            </select>
          </div>
          <div class="field"><label for="c-msg">How can we help?</label><textarea id="c-msg" name="msg" placeholder="Tell us a bit about your question or integration..." required></textarea></div>
          <button type="submit" class="btn lg" style="width:100%">Send Message</button>
        </form>
        <div id="contact-confirm" class="form-success" role="status">
          <h3>Message routed</h3>
          <p data-confirm-msg></p>
        </div>
      </div>
    </div>
  </div>
</section>
'''
    pages["contact.html"] = render_page(
        title="Contact BizLibrary — Sales, Support & API Inquiries",
        description="Contact BizLibrary Sales, Client Support, or Solutions Engineering for Content API and SCIM 2.0 integrations.",
        prefix="",
        active="",
        body_html=contact_body,
    )

    return pages
